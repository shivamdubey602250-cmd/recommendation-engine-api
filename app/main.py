from fastapi import FastAPI

from app.model import RecommendationEngine
from app.schemas import RecommendRequest, RecommendResponse

app = FastAPI(title="Recommendation Engine API", version="0.1.0")
engine = RecommendationEngine()


@app.get("/")
def root():
    return {
        "service": "recommendation-engine-api",
        "docs": "/docs",
        "health": "/health",
        "metrics": "/metrics",
    }


@app.get("/health")
def health():
    return {"status": "ok", "model_version": engine.model_version}


@app.post("/score", response_model=RecommendResponse)
def score(req: RecommendRequest):
    recs, latency_ms = engine.recommend(
        liked_items=req.liked_items,
        category=req.category,
        top_k=req.top_k,
    )
    return {
        "user_id": req.user_id,
        "recommendations": recs,
        "model_version": engine.model_version,
        "latency_ms": latency_ms,
    }


@app.get("/metrics")
def metrics():
    return engine.metrics()


@app.post("/retrain")
def retrain():
    return engine.retrain()

