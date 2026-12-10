import json, os
import logging
import sys
import time
from flask import Flask, jsonify, request, Response, g
from prometheus_client import (
    Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST,
)

STUDENT = "MOHAMED_IHAB_ELSAYED_ABDELMAWLA_20232022054"

app = Flask(__name__)


class JsonFormatter(logging.Formatter):
    def format(self, record):
        data = {
            "time": self.formatTime(record),
            "level": record.levelname,
            "student": STUDENT,
            "message": record.getMessage(),
        }
        return json.dumps(data)


handler = logging.StreamHandler(sys.stdout)
handler.setFormatter(JsonFormatter())
logger = logging.getLogger("todo-app")
logger.setLevel(logging.INFO)
logger.addHandler(handler)

REQUESTS = Counter("app_requests_total", "Total requests",
                   ["method", "endpoint", "status"])
LATENCY = Histogram("app_request_seconds", "Request latency", ["endpoint"])

todos = []

app
@app.before_request
def start_timer():
    g.start = time.time()


@app.after_request
def record_metrics(response):
    endpoint = request.path
    LATENCY.labels(endpoint).observe(time.time() - g.start)
    REQUESTS.labels(request.method, endpoint, response.status_code).inc()
    return response


@app.route("/health")
def health():
    return jsonify(status="ok", student=STUDENT)


@app.route("/todos", methods=["GET"])
def list_todos():
    logger.info("Listing todos, count=%d", len(todos))
    return jsonify(todos)


@app.route("/todos", methods=["POST"])
def add_todo():
    data = request.get_json(silent=True) or {}
    title = data.get("title", "").strip()
    if not title:
        logger.warning("Rejected todo with empty title")
        return jsonify(error="title is required"), 400
    todo = {"id": len(todos) + 1, "title": title}
    todos.append(todo)
    logger.info("Added todo id=%d title=%s", todo["id"], title)
    return jsonify(todo), 201


@app.route("/slow")
def slow():
    time.sleep(1.5)
    logger.info("Slow endpoint called")
    return jsonify(message="this was slow")


@app.route("/error")
def error():
    logger.error("Simulated error triggered")
    return jsonify(error="simulated failure"), 500


@app.route("/metrics")
def metrics():
    return Response(generate_latest(), mimetype=CONTENT_TYPE_LATEST)


if __name__ == "__main__":

    port = int(os.environ.get("PORT", 5000))
    logger.info("Starting app on port %d", port)
    app.run(host="0.0.0.0", port=port)