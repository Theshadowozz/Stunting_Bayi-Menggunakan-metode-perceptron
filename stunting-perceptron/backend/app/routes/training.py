from fastapi import APIRouter

from app.services.model_service import model_service

router = APIRouter(prefix="/api", tags=["Model"])


@router.get("/model/info")
async def get_model_info() -> dict:
    return model_service.get_info()


@router.get("/model/metrics")
async def get_model_metrics() -> dict:
    return model_service.get_metrics()


@router.post("/train")
async def train_model() -> dict:
    metadata = model_service.train()
    return {
        "success": True,
        "message": "Training model berhasil.",
        "ringkasan": {
            "jumlah_epoch": metadata["jumlah_epoch"],
            "jumlah_data_training": metadata["jumlah_data_training"],
            "jumlah_data_testing": metadata["jumlah_data_testing"],
            "metrics": metadata["metrics"],
        },
    }
