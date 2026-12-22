# Recommendation Engine API

FastAPI-based content-overlap recommendation microservice with `/health`, `/score`, `/metrics`, and `/retrain` endpoints.

## Live Demo
- **API Base:** `https://<your-render-url>.onrender.com`
- **Swagger UI (`/docs`):** `https://<your-render-url>.onrender.com/docs`
- **Metrics (`/metrics`):** `https://<your-render-url>.onrender.com/metrics`
- **Health (`/health`):** `https://<your-render-url>.onrender.com/health`

## Endpoints
- `GET /health` — Service and model version check
- `POST /score` — Return top-K recommendations for a user
- `GET /metrics` — Request count and p95 latency
- `POST /retrain` — Bump model version for demo reloads
