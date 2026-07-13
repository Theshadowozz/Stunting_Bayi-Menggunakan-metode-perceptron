import pandas as pd

from app.services.preprocessing import FEATURE_COLUMNS, encode_gender, encode_target, preprocess_dataset


def test_encode_gender() -> None:
    assert encode_gender("Perempuan") == 0
    assert encode_gender("Laki-laki") == 1


def test_encode_target() -> None:
    assert encode_target("Gizi Normal") == 0
    assert encode_target("Normal") == 0
    assert encode_target("Indikasi Stunting") == 1
    assert encode_target("Stunting") == 1


def test_preprocessing_decimal_comma_dan_tanpa_leakage() -> None:
    frame = pd.DataFrame({
        "Umur (Bulan)": [24],
        "Jenis Kelamin": ["Laki-laki"],
        "Tinggi Badan (cm)": ["78,5"],
        "Berat Badan (kg)": ["9,2"],
        "Lingkar Kepala (cm)": ["45,0"],
        "Z-Score TB/U": [-2.5],
        "Kategori TB/U": ["Pendek"],
        "Status Gizi (Label)": ["Indikasi Stunting"],
    })
    result = preprocess_dataset(frame)
    assert list(result.features.columns) == FEATURE_COLUMNS
    assert result.features.iloc[0]["tinggi_badan"] == 78.5
    assert result.target.iloc[0] == 1
