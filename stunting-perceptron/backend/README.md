# Backend Skrining Stunting

FastAPI dan Single Layer Perceptron NumPy untuk klasifikasi `0 = Gizi Normal`, `1 = Indikasi Stunting`.

## Persiapan

```bash
cd backend
python -m venv venv
```

Windows:

```bash
venv\Scripts\activate
```

Linux atau macOS:

```bash
source venv/bin/activate
```

```bash
pip install -r requirements.txt
```

Dataset harus berada di `app/data/Dataset Stunting Balita Kelompok 7 TRPL 2B.xlsx`. Pipeline mencari sheet `Data Balita` secara fleksibel, termasuk nama aktual `📊 Data Balita`.

## Training

```bash
python train.py
```

Parameter opsional:

```bash
python train.py --learning-rate 0.01 --max-epochs 1000 --patience 50
```

Output:

- `app/models/perceptron_model.pkl`
- `app/models/scaler.pkl`
- `app/models/metadata.json`

## Menjalankan API

```bash
uvicorn app.main:app --reload
```

Swagger: `http://localhost:8000/docs`

## Endpoint

- `GET /`
- `GET /api/health`
- `GET /api/model/info`
- `GET /api/model/metrics`
- `POST /api/predict`
- `POST /api/train`
- `GET /api/dataset/summary`

Contoh request:

```json
{
  "nama": "Budi",
  "umur_bulan": 24,
  "jenis_kelamin": "Laki-laki",
  "tinggi_badan": 78.5,
  "berat_badan": 9.2,
  "lingkar_kepala": 45.0
}
```

Contoh error:

```json
{
  "success": false,
  "message": "Model belum dilatih.",
  "detail": null
}
```

## Metodologi dan data leakage

Fitur model hanya:

1. umur dalam bulan
2. jenis kelamin
3. tinggi badan
4. berat badan
5. lingkar kepala

Label diambil dari `Status Gizi (Label)`. `Z-Score TB/U`, `Kategori TB/U`, status, label, dan target tidak pernah masuk matriks fitur. Jika status tidak ada, Z-Score TB/U boleh membentuk label dengan aturan `< -2 = Indikasi Stunting`; kolom tersebut tetap dikeluarkan setelah label terbentuk.

Split dilakukan sebelum standardisasi. `StandardScaler` hanya di-fit pada data training, lalu digunakan untuk training, testing, dan prediksi. Data testing 20%, seed 42, dan stratify digunakan bila jumlah kelas memungkinkan.

Perceptron tidak menghasilkan probabilitas. `tingkat_keyakinan` hanya transformasi sigmoid dari nilai absolut aktivasi.

## Test

```bash
pytest -q
```

Aplikasi bukan pengganti dokter, ahli gizi, posyandu, puskesmas, atau tenaga kesehatan.
