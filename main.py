from fastapi import FastAPI
from routes.offers import router as offers_router

app = FastAPI(
    title="Offer Service API",
    version="1.0.0",
    description="Public API to fetch merchant offers"
)

app.include_router(offers_router, tags=["Offers"])
