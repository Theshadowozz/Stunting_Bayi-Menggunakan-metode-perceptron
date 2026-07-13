from __future__ import annotations

import logging

from fastapi import FastAPI, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.config import get_settings
from app.routes import dataset, prediction, training
from app.services.model_service import (
    ModelNotTrainedError,
    TrainingInProgressError,
    model_service,
)
from app.services.preprocessing import DatasetError

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)
logger = logging.getLogger(__name__)
settings = get_settings()

app = FastAPI(
    title=settings.app_name,
    description="REST API skrining awal risiko stunting menggunakan Single Layer Perceptron.",
    version=settings.app_version,
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(prediction.router)
app.include_router(training.router)
app.include_router(dataset.router)


@app.on_event("startup")
async def startup_event() -> None:
    logger.info("Server dimulai")
    try:
        model_service.load()
    except ModelNotTrainedError:
        logger.warning("Model belum tersedia saat server dimulai")


@app.get("/", tags=["Sistem"])
async def root() -> dict[str, str]:
    return {"message": "API Klasifikasi Stunting dengan Perceptron", "status": "aktif"}


@app.get("/api/health", tags=["Sistem"])
async def health() -> dict[str, str]:
    model_available = model_service.is_loaded or all(
        path.exists() for path in (settings.model_path, settings.scaler_path, settings.metadata_path)
    )
    return {
        "status_server": "aktif",
        "status_model": "siap" if model_available else "belum_dilatih",
    }


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(_: Request, exc: RequestValidationError) -> JSONResponse:
    details = []
    for error in exc.errors():
        field = ".".join(str(part) for part in error["loc"] if part != "body")
        details.append(f"{field}: {error['msg']}")
    return JSONResponse(
        status_code=422,
        content={"success": False, "message": "Input tidak valid.", "detail": "; ".join(details)},
    )


@app.exception_handler(ModelNotTrainedError)
async def model_exception_handler(_: Request, exc: ModelNotTrainedError) -> JSONResponse:
    return JSONResponse(
        status_code=503,
        content={"success": False, "message": str(exc), "detail": None},
    )


@app.exception_handler(DatasetError)
async def dataset_exception_handler(_: Request, exc: DatasetError) -> JSONResponse:
    return JSONResponse(
        status_code=422,
        content={"success": False, "message": str(exc), "detail": None},
    )


@app.exception_handler(TrainingInProgressError)
async def training_exception_handler(_: Request, exc: TrainingInProgressError) -> JSONResponse:
    return JSONResponse(
        status_code=409,
        content={"success": False, "message": str(exc), "detail": None},
    )


@app.exception_handler(HTTPException)
async def http_exception_handler(_: Request, exc: HTTPException) -> JSONResponse:
    return JSONResponse(
        status_code=exc.status_code,
        content={"success": False, "message": str(exc.detail), "detail": None},
    )


@app.exception_handler(Exception)
async def global_exception_handler(_: Request, exc: Exception) -> JSONResponse:
    logger.exception("Error tidak terduga: %s", exc)
    return JSONResponse(
        status_code=500,
        content={
            "success": False,
            "message": "Terjadi kesalahan pada server.",
            "detail": "Silakan periksa log server atau coba kembali.",
        },
    )
