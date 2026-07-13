from fastapi.testclient import TestClient

from app.main import app
from app.services.model_service import model_service

client = TestClient(app)


def test_health_endpoint() -> None:
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json()["status_server"] == "aktif"


def test_input_valid() -> None:
    payload = {
        "nama": "Budi",
        "umur_bulan": 24,
        "jenis_kelamin": "Laki-laki",
        "tinggi_badan": 78.5,
        "berat_badan": 9.2,
        "lingkar_kepala": 45.0,
    }
    response = client.post("/api/predict", json=payload)
    assert response.status_code in {200, 503}


def test_input_tidak_valid() -> None:
    response = client.post("/api/predict", json={"nama": "A", "umur_bulan": 100})
    assert response.status_code == 422
    assert response.json()["success"] is False


def test_prediksi_tanpa_model(monkeypatch) -> None:
    model_service.model = None
    model_service.scaler = None
    model_service.metadata = None
    monkeypatch.setattr(model_service, "load", lambda: (_ for _ in ()).throw(
        __import__("app.services.model_service", fromlist=["ModelNotTrainedError"]).ModelNotTrainedError(
            "Model belum dilatih."
        )
    ))
    payload = {
        "nama": "Budi",
        "umur_bulan": 24,
        "jenis_kelamin": "Laki-laki",
        "tinggi_badan": 78.5,
        "berat_badan": 9.2,
        "lingkar_kepala": 45.0,
    }
    response = client.post("/api/predict", json=payload)
    assert response.status_code == 503
