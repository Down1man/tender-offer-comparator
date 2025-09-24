# Tender Offer Comparator — FastAPI Service

A simple FastAPI backend for comparing procurement / tender offers.  
It ranks offers based on customizable weighted criteria such as price, delivery time, and warranty.

## Features
- `/compare` endpoint: accepts a list of offers and optional weights.
- Criteria supported:
  - `price` (lower is better)
  - `delivery_time` (in days, lower is better)
  - `warranty` (in months, higher is better)
- Returns:
  - Normalized scoring per criterion (0–100 scale).
  - Final weighted score for each offer.
  - Ranking of offers from best to worst.
  - Simple textual report.

## Quickstart (local)

1. Create virtualenv and install requirements:

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

2. Run the app:

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8003
```

3. Example request (using provided JSON file):

```bash
curl -X POST "http://127.0.0.1:8003/compare" \
  -H "Content-Type: application/json" \
  -d @examples/offers.json
```

4. Example JSON response:

```json
{
  "results": [
    {
      "supplier": "Supplier B",
      "score": 92.3,
      "criteria": {"price": 95.0, "delivery_time": 88.0, "warranty": 94.0}
    },
    {
      "supplier": "Supplier A",
      "score": 78.5,
      "criteria": {"price": 80.0, "delivery_time": 75.0, "warranty": 81.0}
    }
  ],
  "report": "Best offer: Supplier B with score 92.3."
}
```

## Notes
- For demo only: criteria and normalization are simple heuristics.
- Extendable with more sophisticated methods (e.g., MCDA, ML-based evaluation).
- You can integrate with LLM to generate natural-language offer comparison reports.
