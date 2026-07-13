from __future__ import annotations

import logging
import re
import unicodedata
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split

logger = logging.getLogger(__name__)

FEATURE_COLUMNS = [
    "umur_bulan",
    "jenis_kelamin",
    "tinggi_badan",
    "berat_badan",
    "lingkar_kepala",
]
TARGET_COLUMN = "target"
PRIMARY_SHEET = "Data Balita"

COLUMN_ALIASES = {
    "umur": "umur_bulan",
    "usia": "umur_bulan",
    "umur_bulan": "umur_bulan",
    "usia_bulan": "umur_bulan",
    "jenis_kelamin": "jenis_kelamin",
    "jk": "jenis_kelamin",
    "tinggi_badan": "tinggi_badan",
    "tinggi_badan_cm": "tinggi_badan",
    "tb": "tinggi_badan",
    "tb_cm": "tinggi_badan",
    "berat_badan": "berat_badan",
    "berat_badan_kg": "berat_badan",
    "bb": "berat_badan",
    "bb_kg": "berat_badan",
    "lingkar_kepala": "lingkar_kepala",
    "lingkar_kepala_cm": "lingkar_kepala",
    "lk": "lingkar_kepala",
    "lk_cm": "lingkar_kepala",
    "status": "status_gizi",
    "status_gizi": "status_gizi",
    "status_gizi_label": "status_gizi",
    "label": "status_gizi",
    "target": "status_gizi",
    "z_score_tb_u": "z_score_tb_u",
    "zscore_tb_u": "z_score_tb_u",
    "kategori_tb_u": "kategori_tb_u",
}

BOUNDS = {
    "umur_bulan": (0, 60),
    "tinggi_badan": (30, 130),
    "berat_badan": (1, 40),
    "lingkar_kepala": (25, 65),
}


class DatasetError(ValueError):
    """Error dataset yang aman ditampilkan melalui API."""


@dataclass
class PreprocessingResult:
    features: pd.DataFrame
    target: pd.Series
    report: dict[str, Any]


def normalize_column_name(value: str) -> str:
    text = unicodedata.normalize("NFKD", str(value)).encode("ascii", "ignore").decode()
    text = text.strip().lower().replace("/", "_")
    return re.sub(r"_+", "_", re.sub(r"[^a-z0-9]+", "_", text)).strip("_")


def resolve_sheet_name(path: Path, requested: str = PRIMARY_SHEET) -> str:
    try:
        names = pd.ExcelFile(path, engine="openpyxl").sheet_names
    except FileNotFoundError as exc:
        raise DatasetError(f"Dataset tidak ditemukan: {path}") from exc
    except Exception as exc:
        raise DatasetError("Gagal membaca daftar sheet pada dataset Excel.") from exc

    requested_normalized = normalize_column_name(requested)
    for name in names:
        normalized = normalize_column_name(name)
        if normalized == requested_normalized or normalized.endswith(f"_{requested_normalized}"):
            return name
    raise DatasetError(f"Sheet '{requested}' tidak ditemukan. Sheet tersedia: {', '.join(names)}")


def read_raw_dataset(path: str | Path) -> pd.DataFrame:
    dataset_path = Path(path)
    sheet = resolve_sheet_name(dataset_path)
    try:
        frame = pd.read_excel(dataset_path, sheet_name=sheet, engine="openpyxl")
    except Exception as exc:
        raise DatasetError(f"Gagal membaca sheet '{sheet}' dari dataset Excel.") from exc
    logger.info("Dataset dibaca dari %s, sheet %s, %d baris", dataset_path, sheet, len(frame))
    return frame


def standardize_columns(frame: pd.DataFrame) -> tuple[pd.DataFrame, dict[str, str]]:
    mapping: dict[str, str] = {}
    for original in frame.columns:
        normalized = normalize_column_name(original)
        canonical = COLUMN_ALIASES.get(normalized)
        if canonical:
            mapping[str(original)] = canonical
    standardized = frame.rename(columns=mapping)
    duplicates = standardized.columns[standardized.columns.duplicated()].tolist()
    if duplicates:
        raise DatasetError(f"Kolom terdeteksi ganda setelah normalisasi: {duplicates}")
    return standardized, mapping


def parse_numeric(series: pd.Series) -> pd.Series:
    cleaned = series.astype("string").str.strip().str.replace(",", ".", regex=False)
    cleaned = cleaned.replace({"": pd.NA, "-": pd.NA, "nan": pd.NA, "None": pd.NA})
    return pd.to_numeric(cleaned, errors="coerce")


def encode_gender(value: Any) -> float:
    normalized = normalize_column_name(str(value))
    mapping = {
        "perempuan": 0.0,
        "p": 0.0,
        "female": 0.0,
        "laki_laki": 1.0,
        "l": 1.0,
        "male": 1.0,
    }
    return mapping.get(normalized, np.nan)


def encode_target(value: Any) -> float:
    normalized = normalize_column_name(str(value))
    mapping = {
        "gizi_normal": 0.0,
        "normal": 0.0,
        "indikasi_stunting": 1.0,
        "stunting": 1.0,
    }
    return mapping.get(normalized, np.nan)


def preprocess_dataset(frame: pd.DataFrame) -> PreprocessingResult:
    standardized, found_mapping = standardize_columns(frame)
    missing_features = [column for column in FEATURE_COLUMNS if column not in standardized.columns]
    if missing_features:
        raise DatasetError(
            "Kolom penting tidak ditemukan: " + ", ".join(missing_features)
            + f". Kolom terbaca: {', '.join(map(str, frame.columns))}"
        )

    target_source = "status_gizi"
    if "status_gizi" in standardized.columns:
        target = standardized["status_gizi"].map(encode_target)
    elif "z_score_tb_u" in standardized.columns:
        z_score = parse_numeric(standardized["z_score_tb_u"])
        target = pd.Series(np.where(z_score.notna(), (z_score < -2).astype(float), np.nan), index=frame.index)
        target_source = "z_score_tb_u"
    else:
        raise DatasetError("Kolom target tidak ditemukan. Diperlukan Status Gizi atau Z-Score TB/U.")

    cleaned = pd.DataFrame(index=frame.index)
    cleaned["umur_bulan"] = parse_numeric(standardized["umur_bulan"])
    cleaned["jenis_kelamin"] = standardized["jenis_kelamin"].map(encode_gender)
    for column in ("tinggi_badan", "berat_badan", "lingkar_kepala"):
        cleaned[column] = parse_numeric(standardized[column])
    cleaned[TARGET_COLUMN] = target

    invalid_reasons: dict[str, int] = {}
    invalid = cleaned.isna().any(axis=1)
    invalid_reasons["nilai_kosong_atau_format_tidak_valid"] = int(invalid.sum())
    for column, (minimum, maximum) in BOUNDS.items():
        outside = cleaned[column].notna() & ~cleaned[column].between(minimum, maximum)
        invalid_reasons[f"{column}_di_luar_batas"] = int(outside.sum())
        invalid |= outside

    valid = cleaned.loc[~invalid].copy()
    valid[TARGET_COLUMN] = valid[TARGET_COLUMN].astype(int)
    report = {
        "jumlah_data_awal": int(len(frame)),
        "jumlah_data_valid": int(len(valid)),
        "jumlah_data_tidak_valid": int(invalid.sum()),
        "alasan_data_tidak_valid": invalid_reasons,
        "kolom_ditemukan": found_mapping,
        "sumber_target": target_source,
        "fitur_model": FEATURE_COLUMNS,
    }
    logger.info("Preprocessing selesai: %d valid, %d dibuang", len(valid), invalid.sum())
    return PreprocessingResult(valid[FEATURE_COLUMNS], valid[TARGET_COLUMN], report)


def load_and_preprocess(path: str | Path) -> PreprocessingResult:
    return preprocess_dataset(read_raw_dataset(path))


def class_distribution(target: pd.Series) -> dict[str, int]:
    counts = target.value_counts().to_dict()
    return {
        "normal": int(counts.get(0, 0)),
        "stunting": int(counts.get(1, 0)),
    }


def split_dataset(
    features: pd.DataFrame,
    target: pd.Series,
    test_size: float = 0.2,
    random_state: int = 42,
) -> tuple[pd.DataFrame, pd.DataFrame, pd.Series, pd.Series, str]:
    distribution = target.value_counts()
    stratify = target if len(distribution) > 1 and int(distribution.min()) >= 2 else None
    note = "Pembagian menggunakan stratify berdasarkan target."
    if stratify is None:
        note = "Stratify tidak digunakan karena salah satu kelas memiliki data kurang dari 2."
    try:
        split = train_test_split(
            features,
            target,
            test_size=test_size,
            random_state=random_state,
            stratify=stratify,
        )
    except ValueError as exc:
        logger.warning("Stratified split gagal: %s. Menggunakan fallback non-stratified.", exc)
        split = train_test_split(features, target, test_size=test_size, random_state=random_state)
        note = f"Fallback non-stratified digunakan: {exc}"
    return (*split, note)
