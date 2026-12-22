from pydantic import BaseModel, Field


class RecommendRequest(BaseModel):
    user_id: str = Field(..., min_length=1)
    liked_items: list[str] = Field(default_factory=list)
    category: str | None = None
    top_k: int = Field(3, ge=1, le=10)


class RecommendedItem(BaseModel):
    item_id: str
    title: str
    category: str
    score: float


class RecommendResponse(BaseModel):
    user_id: str
    recommendations: list[RecommendedItem]
    model_version: str
    latency_ms: float
  
