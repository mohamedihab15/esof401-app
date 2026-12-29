# ESOF401 Final Project – To-Do API: Deploy & Observe

**Student:** [MOHAMED IHAB ELSAYED ABD ELMAWLA] – [ 20232022054]

## Overview
A small Flask To-Do API with a `/health` endpoint, a `/metrics` endpoint for Prometheus, structured JSON logs and a pytest test. It is packaged with Docker, built and tested by GitHub Actions, and monitored with Prometheus and Grafana.

## Tools Used
| Phase | Tool |
|---|---|
| Packaging | Docker + Docker Compose |
| Deployment (CI/CD) | GitHub Actions |
| Monitoring | Prometheus + Grafana |

## Architecture
[Insert architecture diagram here]

## API Endpoints
| Method | Path | Description |
|---|---|---|
| GET | `/health` | Application status |
| GET | `/todos` | List all todos |
| POST | `/todos` | Add a todo (`{"title": "..."}`) |
| GET | `/error` | Simulated error (for demo) |
| GET | `/metrics` | Prometheus metrics |

## How to Run
1. Clone the repository:
   ```bash
   git clone [repo-url]
   cd [repo-name]
   ```
2. Create the environment file and set a Grafana password:
   ```bash
   cp .env.example .env
   ```
3. Start everything:
   ```bash
   docker compose up --build
   ```
4. Open the services:
   - App: http://localhost:5001/health
   - Prometheus: http://localhost:9090 (Status → Targets)
   - Grafana: http://localhost:3000 (user `admin`, password from `.env`)

## Generate Traffic
```bash
curl localhost:5001/todos
curl -X POST localhost:5001/todos -H "Content-Type: application/json" -d '{"title":"test"}'
curl localhost:5001/error
```
Then check the metrics in Prometheus/Grafana and the JSON logs with:
```bash
docker logs esof401-app
```

## Run Tests Locally
```bash
pip install -r requirements.txt
python -m pytest -v
```

## CI/CD Pipeline
Defined in `.github/workflows/`. On every push to `main` and on pull requests:
1. **Build** – install dependencies
2. **Test** – run pytest
3. **Package** – build the Docker image

On `main`, the image is also pushed to GitHub Container Registry (GHCR).

## Notes
No secrets are stored in the repository. The Grafana password is read from `.env` (ignored by git); the GHCR login uses the built-in `GITHUB_TOKEN`.
