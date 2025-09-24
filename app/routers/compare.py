from fastapi import APIRouter
from pydantic import BaseModel
from typing import List, Dict, Optional

router = APIRouter()

class Offer(BaseModel):
    supplier: str
    price: float
    delivery_time: int
    warranty: int

class CompareRequest(BaseModel):
    offers: List[Offer]
    weights: Optional[Dict[str, float]] = None

def normalize(values: List[float], higher_is_better: bool = True) -> List[float]:
    if not values:
        return []
    min_v, max_v = min(values), max(values)
    if max_v == min_v:
        return [100.0 for _ in values]
    normed = []
    for v in values:
        if higher_is_better:
            score = 100 * (v - min_v) / (max_v - min_v)
        else:
            score = 100 * (max_v - v) / (max_v - min_v)
        normed.append(round(score, 2))
    return normed

@router.post("/compare")
async def compare_offers(req: CompareRequest):
    offers = req.offers
    weights = req.weights or {"price": 0.5, "delivery_time": 0.3, "warranty": 0.2}
    # normalize criteria
    prices = [o.price for o in offers]
    deliveries = [o.delivery_time for o in offers]
    warranties = [o.warranty for o in offers]
    price_scores = normalize(prices, higher_is_better=False)
    delivery_scores = normalize(deliveries, higher_is_better=False)
    warranty_scores = normalize(warranties, higher_is_better=True)
    results = []
    for idx, o in enumerate(offers):
        crit = {
            "price": price_scores[idx],
            "delivery_time": delivery_scores[idx],
            "warranty": warranty_scores[idx],
        }
        score = (
            crit["price"] * weights.get("price", 0) +
            crit["delivery_time"] * weights.get("delivery_time", 0) +
            crit["warranty"] * weights.get("warranty", 0)
        )
        results.append({
            "supplier": o.supplier,
            "score": round(score, 2),
            "criteria": crit
        })
    results_sorted = sorted(results, key=lambda r: r["score"], reverse=True)
    best = results_sorted[0] if results_sorted else None
    report = f"Best offer: {best['supplier']} with score {best['score']}." if best else "No offers."
    return {"results": results_sorted, "report": report}
