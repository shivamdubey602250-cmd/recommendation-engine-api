# Recommendation Engine API

FastAPI-based content-overlap recommendation microservice with `/health`, `/score`, `/metrics`, and `/retrain` endpoints.

## Live Demo
• API Base: [https://recommendation-engine-api-514z.onrender.com](https://recommendation-engine-api-514z.onrender.com)
• Swagger UI (/docs): [https://recommendation-engine-api-514z.onrender.com/docs](https://recommendation-engine-api-514z.onrender.com/docs)
• Metrics (/metrics): [https://recommendation-engine-api-514z.onrender.com/metrics](https://recommendation-engine-api-514z.onrender.com/metrics)
• Health (/health): [https://recommendation-engine-api-514z.onrender.com/health](https://recommendation-engine-api-514z.onrender.com/health)

## Endpoints
- `GET /health` — Service and model version check
- `POST /score` — Return top-K recommendations for a user
- `GET /metrics` — Request count and p95 latency
- `POST /retrain` — Bump model version for demo reloads
