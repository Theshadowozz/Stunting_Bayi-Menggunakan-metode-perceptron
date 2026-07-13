from functools import lru_cache
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


BASE_DIR = Path(__file__).resolve().parent


class Settings(BaseSettings):
    """Konfigurasi aplikasi dari environment variable."""

    app_name: str = "API Klasifikasi Stunting dengan Perceptron"
    app_version: str = "1.0.0"
    dataset_path: Path = BASE_DIR / "data" / "Dataset Stunting Balita Kelompok 7 TRPL 2B.xlsx"
    model_dir: Path = BASE_DIR / "models"
    model_filename: str = "perceptron_model.pkl"
    scaler_filename: str = "scaler.pkl"
    metadata_filename: str = "metadata.json"
    cors_origins: str = "http://localhost:5173,http://127.0.0.1:5173"
    learning_rate: float = 0.01
    max_epochs: int = 1000
    patience: int = 50
    test_size: float = 0.2
    random_state: int = 42

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    @property
    def model_path(self) -> Path:
        return self.model_dir / self.model_filename

    @property
    def scaler_path(self) -> Path:
        return self.model_dir / self.scaler_filename

    @property
    def metadata_path(self) -> Path:
        return self.model_dir / self.metadata_filename

    @property
    def allowed_origins(self) -> list[str]:
        return [origin.strip() for origin in self.cors_origins.split(",") if origin.strip()]


@lru_cache
def get_settings() -> Settings:
    return Settings()
