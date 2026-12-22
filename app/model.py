import time

CATALOG = [
    {
        "item_id": "itm_101",
        "title": "Python ML Crash Course",
        "category": "courses",
        "tags": {"python", "ml", "fastapi"},
    },
    {
        "item_id": "itm_102",
        "title": "System Design Basics",
        "category": "courses",
        "tags": {"api", "scaling", "backend"},
    },
    {
        "item_id": "itm_103",
        "title": "SQL for Data Analysts",
        "category": "courses",
        "tags": {"sql", "data", "analytics"},
    },
    {
        "item_id": "itm_201",
        "title": "Mechanical Keychron Keyboard",
        "category": "electronics",
        "tags": {"desk", "typing", "tech"},
    },
    {
        "item_id": "itm_202",
        "title": "USB-C Laptop Stand",
        "category": "electronics",
        "tags": {"desk", "ergonomic", "tech"},
    },
    {
        "item_id": "itm_301",
        "title": "Designing Data-Intensive Apps",
        "category": "books",
        "tags": {"backend", "data", "architecture"},
    },
]


class RecommendationEngine:
    def __init__(self) -> None:
        self.model_version = "content_overlap_v1"
        self.total_scored = 0
        self.latencies_ms: list[float] = []

    def recommend(
        self,
        liked_items: list[str],
        category: str | None,
        top_k: int,
    ) -> tuple[list[dict], float]:
        start = time.perf_counter()
        liked_set = set(liked_items)

        liked_tags: set[str] = set()
        for item in CATALOG:
            if item["item_id"] in liked_set:
                liked_tags.update(item["tags"])

        scored: list[dict] = []
        for item in CATALOG:
            if item["item_id"] in liked_set:
                continue
            if category and item["category"].lower() != category.lower():
                continue

            overlap = len(item["tags"].intersection(liked_tags))
            score = round(0.5 + 0.2 * overlap, 3)
            scored.append(
                {
                    "item_id": item["item_id"],
                    "title": item["title"],
                    "category": item["category"],
                    "score": score,
                }
            )

        scored.sort(key=lambda x: x["score"], reverse=True)
        latency_ms = round((time.perf_counter() - start) * 1000, 3)

        self.total_scored += 1
        self.latencies_ms.append(latency_ms)
        return scored[:top_k], latency_ms

    def metrics(self) -> dict:
        if not self.latencies_ms:
            return {"total_scored": 0, "p95_latency_ms": 0.0}
        ordered = sorted(self.latencies_ms)
        idx = int(0.95 * (len(ordered) - 1))
        return {
            "total_scored": self.total_scored,
            "p95_latency_ms": ordered[idx],
        }

    def retrain(self) -> dict:
        self.model_version = "content_overlap_v2"
        return {"status": "retrained", "model_version": self.model_version}

