from app import app


def test_health():
    client = app.test_client()
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json()["status"] == "ok"


def test_add_todo_requires_title():
    client = app.test_client()
    response = client.post("/todos", json={"title": ""})
    assert response.status_code == 400