from fastapi import APIRouter
from models.offer import OfferResponse
import json
import os

router = APIRouter()

DATA_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "sample_data/offers.json")

@router.get("/offers", response_model=OfferResponse)
def get_offers():
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)
    return data
