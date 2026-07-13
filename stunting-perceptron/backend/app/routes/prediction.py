from fastapi import APIRouter

from app.schemas import PredictionInput, PredictionResponse
from app.services.model_service import model_service

router = APIRouter(prefix="/api", tags=["Prediksi"])


@router.post("/predict", response_model=PredictionResponse)
async def predict_stunting(data: PredictionInput) -> dict:
    """Klasifikasikan risiko stunting dari data antropometri balita."""
    return model_service.predict(data.model_dump())
