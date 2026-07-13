from __future__ import annotations

import argparse
import json
import logging

from app.config import get_settings
from app.services.model_service import ModelService


def parse_args() -> argparse.Namespace:
    settings = get_settings()
    parser = argparse.ArgumentParser(description="Latih Single Layer Perceptron untuk skrining stunting.")
    parser.add_argument("--learning-rate", type=float, default=settings.learning_rate)
    parser.add_argument("--max-epochs", type=int, default=settings.max_epochs)
    parser.add_argument("--patience", type=int, default=settings.patience)
    return parser.parse_args()


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(asctime)s | %(levelname)s | %(message)s")
    args = parse_args()
    service = ModelService()
    metadata = service.train(args.learning_rate, args.max_epochs, args.patience)
    preprocessing = metadata["preprocessing"]
    print("\nKolom yang ditemukan:")
    for original, canonical in preprocessing["kolom_ditemukan"].items():
        print(f"- {original} = {canonical}")
    print(f"\nData awal: {preprocessing['jumlah_data_awal']}")
    print(f"Data valid: {preprocessing['jumlah_data_valid']}")
    print(f"Data dibuang: {preprocessing['jumlah_data_tidak_valid']}")
    print("\nDistribusi kelas:")
    print(json.dumps(metadata["distribusi_kelas"], ensure_ascii=False, indent=2))
    print("\nHasil evaluasi:")
    metrics = {k: v for k, v in metadata["metrics"].items() if k != "training_history"}
    print(json.dumps(metrics, ensure_ascii=False, indent=2))
    print(f"\nEpoch: {metadata['jumlah_epoch']} ({metadata['alasan_berhenti']})")
    print(f"Model tersimpan: {service.settings.model_path}")
    print(f"Scaler tersimpan: {service.settings.scaler_path}")
    print(f"Metadata tersimpan: {service.settings.metadata_path}")


if __name__ == "__main__":
    main()
