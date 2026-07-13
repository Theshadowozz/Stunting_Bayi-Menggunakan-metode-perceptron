from typing import Literal

from pydantic import BaseModel, Field, field_validator


class PredictionInput(BaseModel):
    nama: str = Field(min_length=2, max_length=100)
    umur_bulan: float = Field(ge=0, le=60)
    jenis_kelamin: Literal["Laki-laki", "Perempuan"]
    tinggi_badan: float = Field(ge=30, le=130)
    berat_badan: float = Field(ge=1, le=40)
    lingkar_kepala: float = Field(ge=25, le=65)

    @field_validator("nama")
    @classmethod
    def validate_nama(cls, value: str) -> str:
        cleaned = " ".join(value.split())
        if len(cleaned) < 2:
            raise ValueError("Nama minimal 2 karakter.")
        return cleaned

    @field_validator("jenis_kelamin", mode="before")
    @classmethod
    def validate_gender(cls, value: str) -> str:
        if value not in {"Laki-laki", "Perempuan"}:
            raise ValueError("Jenis kelamin harus 'Laki-laki' atau 'Perempuan'.")
        return value


class PredictionResponse(BaseModel):
    nama: str
    prediksi: int
    status: str
    nilai_aktivasi: float
    tingkat_keyakinan: float
    confidence_note: str
    pesan: str


class ErrorResponse(BaseModel):
    success: bool = False
    message: str
    detail: str | None = None
