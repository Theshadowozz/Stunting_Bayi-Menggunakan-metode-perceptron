from __future__ import annotations

import json
import logging
import math
import os
import threading
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import joblib
import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler

from app.config import Settings, get_settings
from app.services.evaluation import evaluate_binary_classification
from app.services.perceptron import Perceptron
from app.services.preprocessing import (
    FEATURE_COLUMNS,
    class_distribution,
    load_and_preprocess,
    split_dataset,
)

logger = logging.getLogger(__name__)


class ModelNotTrainedError(FileNotFoundError):
    """Model belum tersedia."""


class TrainingInProgressError(RuntimeError):
    """Training lain sedang berjalan."""


class ModelService:
    """Mengelola training, penyimpanan, pemuatan, dan prediksi model."""

    def __init__(self, settings: Settings | None = None) -> None:
        self.settings = settings or get_settings()
        self.model: Perceptron | None = None
        self.scaler: StandardScaler | None = None
        self.metadata: dict[str, Any] | None = None
        self._training_lock = threading.Lock()

    @property
    def is_loaded(self) -> bool:
        return self.model is not None and self.scaler is not None and self.metadata is not None

    def load(self) -> None:
        paths = (self.settings.model_path, self.settings.scaler_path, self.settings.metadata_path)
        if not all(path.exists() for path in paths):
            raise ModelNotTrainedError("Model belum dilatih. Jalankan python train.py terlebih dahulu.")
        try:
            self.model = joblib.load(self.settings.model_path)
            self.scaler = joblib.load(self.settings.scaler_path)
            self.metadata = json.loads(self.settings.metadata_path.read_text(encoding="utf-8"))
        except Exception as exc:
            raise ModelNotTrainedError("Artefak model gagal dimuat atau tidak lengkap.") from exc
        logger.info("Model dimuat dari %s", self.settings.model_path)

    def ensure_loaded(self) -> None:
        if not self.is_loaded:
            self.load()

    @staticmethod
    def _atomic_joblib_dump(value: Any, path: Path) -> None:
        temporary = path.with_suffix(path.suffix + ".tmp")
        joblib.dump(value, temporary)
        os.replace(temporary, path)

    @staticmethod
    def _atomic_json_dump(value: dict[str, Any], path: Path) -> None:
        temporary = path.with_suffix(path.suffix + ".tmp")
        temporary.write_text(json.dumps(value, ensure_ascii=False, indent=2), encoding="utf-8")
        os.replace(temporary, path)

    def train(
        self,
        learning_rate: float | None = None,
        max_epochs: int | None = None,
        patience: int | None = None,
    ) -> dict[str, Any]:
        if not self._training_lock.acquire(blocking=False):
            raise TrainingInProgressError("Training model sedang berlangsung. Coba kembali setelah selesai.")
        try:
            logger.info("Training dimulai")
            processed = load_and_preprocess(self.settings.dataset_path)
            if len(processed.features) < 5 or processed.target.nunique() < 2:
                raise ValueError("Data valid tidak cukup atau hanya memiliki satu kelas untuk training.")

            x_train, x_test, y_train, y_test, split_note = split_dataset(
                processed.features,
                processed.target,
                self.settings.test_size,
                self.settings.random_state,
            )
            scaler = StandardScaler()
            x_train_scaled = scaler.fit_transform(x_train)
            x_test_scaled = scaler.transform(x_test)
            model = Perceptron(
                learning_rate=learning_rate or self.settings.learning_rate,
                max_epochs=max_epochs or self.settings.max_epochs,
                patience=patience or self.settings.patience,
            ).fit(x_train_scaled, y_train.to_numpy())
            predictions = model.predict(x_test_scaled)
            metrics = evaluate_binary_classification(y_test.to_numpy(), predictions)
            metrics["training_history"] = model.history

            metadata = {
                "nama_model": "Single Layer Perceptron",
                "fitur": FEATURE_COLUMNS,
                "learning_rate": model.learning_rate,
                "max_epochs": model.max_epochs,
                "patience": model.patience,
                "jumlah_epoch": model.epochs_trained,
                "alasan_berhenti": model.stop_reason,
                "jumlah_data_training": int(len(x_train)),
                "jumlah_data_testing": int(len(x_test)),
                "tanggal_pelatihan": datetime.now(timezone.utc).isoformat(),
                "distribusi_kelas": {
                    "keseluruhan": class_distribution(processed.target),
                    "training": class_distribution(y_train),
                    "testing": class_distribution(y_test),
                },
                "catatan_split": split_note,
                "preprocessing": processed.report,
                "metrics": metrics,
                "status_model": "siap",
            }

            self.settings.model_dir.mkdir(parents=True, exist_ok=True)
            try:
                self._atomic_joblib_dump(model, self.settings.model_path)
                self._atomic_joblib_dump(scaler, self.settings.scaler_path)
                self._atomic_json_dump(metadata, self.settings.metadata_path)
            except Exception as exc:
                logger.exception("Gagal menyimpan model")
                raise OSError("Gagal menyimpan model, scaler, atau metadata.") from exc

            self.model, self.scaler, self.metadata = model, scaler, metadata
            logger.info("Training selesai dengan accuracy %.4f", metrics["accuracy"])
            return metadata
        finally:
            self._training_lock.release()

    def predict(self, payload: dict[str, Any]) -> dict[str, Any]:
        self.ensure_loaded()
        assert self.model is not None and self.scaler is not None
        gender = 1.0 if payload["jenis_kelamin"] == "Laki-laki" else 0.0
        features = pd.DataFrame([{
            "umur_bulan": payload["umur_bulan"],
            "jenis_kelamin": gender,
            "tinggi_badan": payload["tinggi_badan"],
            "berat_badan": payload["berat_badan"],
            "lingkar_kepala": payload["lingkar_kepala"],
        }], columns=FEATURE_COLUMNS)
        scaled = self.scaler.transform(features)
        activation = float(self.model.net_input(scaled[0]))
        prediction = int(self.model.step_function(activation))
        confidence = 1.0 / (1.0 + math.exp(-min(abs(activation), 700.0))) * 100
        logger.info("Prediksi dilakukan dengan kelas %d", prediction)
        return {
            "nama": payload["nama"],
            "prediksi": prediction,
            "status": "Indikasi Stunting" if prediction == 1 else "Gizi Normal",
            "nilai_aktivasi": round(activation, 4),
            "tingkat_keyakinan": round(confidence, 2),
            "confidence_note": "Skor keyakinan merupakan transformasi nilai aktivasi, bukan probabilitas klinis.",
            "pesan": "Hasil ini hanya merupakan skrining awal dan bukan diagnosis medis.",
        }

    def get_info(self) -> dict[str, Any]:
        self.ensure_loaded()
        assert self.metadata is not None
        keys = [
            "nama_model", "fitur", "learning_rate", "jumlah_epoch",
            "jumlah_data_training", "jumlah_data_testing", "tanggal_pelatihan",
            "distribusi_kelas", "status_model",
        ]
        return {key: self.metadata[key] for key in keys}

    def get_metrics(self) -> dict[str, Any]:
        self.ensure_loaded()
        assert self.metadata is not None
        metrics = dict(self.metadata["metrics"])
        metrics["distribusi_kelas"] = self.metadata["distribusi_kelas"]
        return metrics

    def dataset_summary(self) -> dict[str, Any]:
        processed = load_and_preprocess(self.settings.dataset_path)
        distribution = class_distribution(processed.target)
        total_valid = len(processed.features)
        statistics = {}
        for column in FEATURE_COLUMNS:
            values = processed.features[column]
            statistics[column] = {
                "minimum": round(float(values.min()), 3),
                "maksimum": round(float(values.max()), 3),
                "rata_rata": round(float(values.mean()), 3),
            }
        return {
            "jumlah_data": processed.report["jumlah_data_awal"],
            "jumlah_data_valid": total_valid,
            "jumlah_data_tidak_valid": processed.report["jumlah_data_tidak_valid"],
            "jumlah_stunting": distribution["stunting"],
            "jumlah_normal": distribution["normal"],
            "persentase_stunting": round(distribution["stunting"] / total_valid * 100, 2),
            "persentase_normal": round(distribution["normal"] / total_valid * 100, 2),
            "statistik_fitur": statistics,
        }


model_service = ModelService()
