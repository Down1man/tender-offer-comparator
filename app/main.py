from fastapi import FastAPI
from app.routers import compare

app = FastAPI(title="Tender Offer Comparator")

app.include_router(compare.router, tags=["compare"])

@app.get("/")
async def root():
    return {"status": "ok", "service": "Tender Offer Comparator"}
