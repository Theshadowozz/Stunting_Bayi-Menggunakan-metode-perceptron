from fastapi import APIRouter

from app.services.model_service import model_service

router = APIRouter(prefix="/api/dataset", tags=["Dataset"])


@router.get("/summary")
async def get_dataset_summary() -> dict:
    return model_service.dataset_summary()
