# Sistem Skrining Stunting Balita

Aplikasi full-stack untuk skrining awal risiko stunting dengan Single Layer Perceptron buatan sendiri, FastAPI, React, dan Tailwind CSS.

> Hasil hanya untuk skrining awal dan pembelajaran, bukan diagnosis medis.

## Dokumentasi Lengkap

Penjelasan menyeluruh tentang arsitektur, dataset, preprocessing, metode Perceptron, training, evaluasi, prediksi, API, frontend, pengujian, dan alur presentasi tersedia di:

**[Dokumentasi Alur Program](docs/ALUR_PROGRAM.md)**

## Struktur

- `backend/` — API, preprocessing, training, model, dan test.
- `frontend/` — antarmuka React responsif.

## Jalankan

Terminal pertama:

```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python train.py
uvicorn app.main:app --reload
```

Terminal kedua:

```bash
cd frontend
npm install
npm run dev
```

Buka `http://localhost:5173`. Swagger tersedia di `http://localhost:8000/docs`.

# Dokumentasi Lengkap Sistem Skrining Stunting Balita

## Daftar Isi

1. [Gambaran Umum](#1-gambaran-umum)
2. [Tujuan dan Ruang Lingkup](#2-tujuan-dan-ruang-lingkup)
3. [Teknologi yang Digunakan](#3-teknologi-yang-digunakan)
4. [Arsitektur Sistem](#4-arsitektur-sistem)
5. [Struktur Proyek](#5-struktur-proyek)
6. [Dataset](#6-dataset)
7. [Preprocessing Data](#7-preprocessing-data)
8. [Pembagian Data dan Standardisasi](#8-pembagian-data-dan-standardisasi)
9. [Metode Single Layer Perceptron](#9-metode-single-layer-perceptron)
10. [Proses Training](#10-proses-training)
11. [Evaluasi Model](#11-evaluasi-model)
12. [Penyimpanan Model](#12-penyimpanan-model)
13. [Alur Prediksi](#13-alur-prediksi)
14. [Backend dan REST API](#14-backend-dan-rest-api)
15. [Frontend](#15-frontend)
16. [Validasi, Error Handling, dan Logging](#16-validasi-error-handling-dan-logging)
17. [Pengujian](#17-pengujian)
18. [Cara Menjalankan Aplikasi](#18-cara-menjalankan-aplikasi)
19. [Alur Presentasi atau Demonstrasi](#19-alur-presentasi-atau-demonstrasi)
20. [Keterbatasan dan Pengembangan Berikutnya](#20-keterbatasan-dan-pengembangan-berikutnya)
21. [Glosarium](#21-glosarium)

---

## 1. Gambaran Umum

Sistem Skrining Stunting Balita adalah aplikasi web full-stack yang mengklasifikasikan data balita ke dalam dua kelas:

| Nilai | Kelas |
|---:|---|
| `0` | Gizi Normal |
| `1` | Indikasi Stunting |

Klasifikasi dilakukan oleh **Single Layer Perceptron** yang dibuat sendiri menggunakan Python dan NumPy. Model menerima lima fitur antropometri, melakukan perhitungan linear, kemudian memilih kelas berdasarkan fungsi aktivasi step.

Aplikasi terdiri dari:

- **Frontend React** untuk menerima data pengguna dan menampilkan hasil.
- **Backend FastAPI** untuk validasi, prediksi, training, informasi model, dan ringkasan dataset.
- **Pipeline machine learning** untuk membersihkan dataset, membagi data, melakukan standardisasi, melatih Perceptron, dan mengevaluasi model.
- **Artefak model** untuk menyimpan model, scaler, dan metadata hasil training.

> **Disclaimer medis:** Sistem hanya digunakan untuk skrining awal dan pembelajaran. Hasilnya bukan diagnosis medis dan tidak menggantikan dokter, ahli gizi, posyandu, puskesmas, atau tenaga kesehatan.

## 2. Tujuan dan Ruang Lingkup

### 2.1 Tujuan

1. Menerapkan konsep Single Layer Perceptron pada kasus klasifikasi biner.
2. Menunjukkan proses machine learning dari data mentah sampai aplikasi web.
3. Memberikan skrining awal berdasarkan data antropometri balita.
4. Menampilkan evaluasi model secara lebih lengkap daripada accuracy saja.
5. Mencegah data leakage dalam proses training.

### 2.2 Ruang lingkup

Sistem menggunakan lima data masukan:

1. Umur dalam bulan.
2. Jenis kelamin.
3. Tinggi badan dalam sentimeter.
4. Berat badan dalam kilogram.
5. Lingkar kepala dalam sentimeter.

Sistem tidak menggunakan riwayat penyakit, pola makan, kondisi keluarga, pemeriksaan klinis, atau faktor medis lain. Karena itu, hasil hanya menunjukkan pola yang dipelajari dari dataset dan tidak dapat dianggap sebagai keputusan klinis.

## 3. Teknologi yang Digunakan

| Bagian | Teknologi | Fungsi |
|---|---|---|
| Bahasa backend | Python | Preprocessing, training, model, dan API |
| Framework backend | FastAPI | REST API dan Swagger |
| Machine learning | NumPy | Implementasi Perceptron |
| Pengolahan data | Pandas, openpyxl | Membaca dan membersihkan Excel |
| Split dan scaler | scikit-learn | `train_test_split` dan `StandardScaler` |
| Penyimpanan | joblib, JSON | Model, scaler, dan metadata |
| Validasi API | Pydantic | Validasi request |
| Frontend | React + Vite | Antarmuka web |
| Styling | Tailwind CSS | Desain responsif |
| HTTP client | Axios | Komunikasi frontend-backend |
| Grafik | Recharts | Grafik error training |
| Ikon | Lucide React | Ikon antarmuka |
| Pengujian | pytest, HTTPX | Unit test dan API test |

## 4. Arsitektur Sistem

```mermaid
flowchart LR
    U[Pengguna] --> F[Frontend React]
    F -->|Axios JSON| A[FastAPI REST API]
    A --> V[Pydantic Validation]
    V --> M[ModelService]
    M --> S[StandardScaler]
    S --> P[Single Layer Perceptron]
    P --> R[Hasil Klasifikasi]
    R --> A
    A -->|JSON Response| F
    F --> U

    D[(Dataset Excel)] --> PP[Preprocessing]
    PP --> T[Train-Test Split]
    T --> S2[Fit Scaler pada Training]
    S2 --> PT[Training Perceptron]
    PT --> E[Evaluasi]
    E --> AR[(Model, Scaler, Metadata)]
    AR --> M
```

Arsitektur memiliki dua alur utama:

1. **Alur training**, mulai dari dataset Excel sampai artefak model tersimpan.
2. **Alur prediksi**, mulai dari form React sampai respons hasil skrining.

## 5. Struktur Proyek

```text
stunting-perceptron/
├── backend/
│   ├── app/
│   │   ├── main.py                 # FastAPI, CORS, health, error handler
│   │   ├── config.py               # Konfigurasi dan path
│   │   ├── schemas.py              # Schema dan validasi request
│   │   ├── routes/
│   │   │   ├── prediction.py       # Endpoint prediksi
│   │   │   ├── training.py         # Endpoint model dan retraining
│   │   │   └── dataset.py          # Endpoint ringkasan dataset
│   │   ├── services/
│   │   │   ├── preprocessing.py    # Pembersihan dan split data
│   │   │   ├── perceptron.py       # Implementasi model
│   │   │   ├── evaluation.py       # Perhitungan metrik
│   │   │   └── model_service.py    # Lifecycle model
│   │   ├── data/                    # Dataset Excel
│   │   └── models/                  # Model, scaler, metadata
│   ├── tests/                       # Test backend
│   └── train.py                     # Training melalui terminal
├── frontend/
│   ├── src/
│   │   ├── components/              # Komponen UI reusable
│   │   ├── pages/                   # Halaman aplikasi
│   │   ├── services/api.js          # Axios service
│   │   ├── App.jsx                  # Routing
│   │   └── main.jsx                 # Entry React
│   └── package.json
├── docs/
│   └── ALUR_PROGRAM.md
└── README.md
```

### 5.1 Tanggung jawab modul backend

- `main.py`: membuat aplikasi FastAPI, memasang CORS, memuat router, menyediakan health check, dan menangani exception.
- `config.py`: menyimpan parameter training, lokasi dataset, lokasi model, dan origin frontend.
- `schemas.py`: mendefinisikan format request prediksi serta batas nilai input.
- `preprocessing.py`: membaca Excel, mencari sheet, memetakan kolom, membersihkan nilai, membuat target, dan membagi dataset.
- `perceptron.py`: implementasi algoritma Single Layer Perceptron.
- `evaluation.py`: menghitung confusion matrix dan metrik.
- `model_service.py`: menghubungkan preprocessing, training, evaluasi, penyimpanan, pemuatan, dan prediksi.
- `train.py`: entry point training menggunakan perintah `python train.py`.

### 5.2 Tanggung jawab frontend

- `App.jsx`: mendefinisikan route Beranda, Prediksi, Evaluasi, dan Tentang.
- `PredictionForm.jsx`: menerima dan memvalidasi input.
- `PredictionResult.jsx`: menampilkan hasil dari API.
- `ModelEvaluationPage.jsx`: menampilkan metrik, confusion matrix, dan grafik error per epoch.
- `api.js`: mengirim request Axios dan menyederhanakan pesan error.

## 6. Dataset

### 6.1 Lokasi dan sheet

Dataset disimpan di:

```text
backend/app/data/Dataset Stunting Balita Kelompok 7 TRPL 2B.xlsx
```

Sheet sumber utama di file Excel bernama `📊 Data Balita`. Program mencari nama logis `Data Balita` secara fleksibel, sehingga emoji atau variasi karakter di depan nama sheet tetap dapat dikenali.

### 6.2 Data aktual

| Informasi | Jumlah |
|---|---:|
| Data awal | 300 |
| Data valid | 300 |
| Data dibuang | 0 |
| Gizi Normal | 215 atau 71,67% |
| Indikasi Stunting | 85 atau 28,33% |

Dataset tidak seimbang sempurna karena jumlah kelas normal lebih besar daripada kelas stunting. Kondisi ini menjadi alasan accuracy tidak boleh dipakai sebagai satu-satunya ukuran kinerja.

### 6.3 Kolom mentah relevan

- `Jenis Kelamin`
- `Umur (Bulan)`
- `Tinggi Badan (cm)`
- `Berat Badan (kg)`
- `Lingkar Kepala (cm)`
- `Z-Score TB/U`
- `Z-Score BB/U`
- `Kategori TB/U`
- `Kategori BB/U`
- `Status Gizi (Label)`

### 6.4 Fitur dan target model

| Kolom model | Sumber | Penggunaan |
|---|---|---|
| `umur_bulan` | Umur (Bulan) | Fitur |
| `jenis_kelamin` | Jenis Kelamin | Fitur |
| `tinggi_badan` | Tinggi Badan (cm) | Fitur |
| `berat_badan` | Berat Badan (kg) | Fitur |
| `lingkar_kepala` | Lingkar Kepala (cm) | Fitur |
| `target` | Status Gizi (Label) | Label |

Encoding kategori:

| Nilai asli | Nilai numerik |
|---|---:|
| Perempuan | 0 |
| Laki-laki | 1 |
| Gizi Normal / Normal | 0 |
| Indikasi Stunting / Stunting | 1 |

### 6.5 Pencegahan data leakage

`Z-Score TB/U`, `Kategori TB/U`, `Status Gizi`, `Label`, dan `Target` tidak digunakan sebagai fitur.

Alasannya: label stunting berkaitan langsung dengan batas Z-Score TB/U. Jika Z-Score atau kategori TB/U dimasukkan sebagai fitur, model menerima informasi yang hampir sama dengan jawaban target. Evaluasi dapat terlihat sangat tinggi, tetapi model tidak benar-benar belajar pola dari data antropometri. Kondisi ini disebut **data leakage**.

Jika kolom status tidak tersedia, program memiliki fallback:

```text
Z-Score TB/U < -2  → target 1
Z-Score TB/U >= -2 → target 0
```

Setelah target dibuat, Z-Score tetap tidak dimasukkan ke fitur.

## 7. Preprocessing Data

```mermaid
flowchart TD
    A[File Excel] --> B[Cari sheet Data Balita]
    B --> C[Normalisasi nama kolom]
    C --> D[Petakan alias kolom]
    D --> E[Konversi angka dan koma desimal]
    E --> F[Encode jenis kelamin]
    F --> G[Encode target]
    G --> H[Validasi nilai kosong dan batas]
    H --> I{Baris valid?}
    I -->|Tidak| J[Buang dan catat alasan]
    I -->|Ya| K[Ambil lima fitur]
    K --> L[Dataset bersih]
```

### 7.1 Pencarian sheet

Program membaca daftar sheet melalui Pandas dan openpyxl. Nama sheet dinormalisasi agar `📊 Data Balita` dapat cocok dengan nama yang diminta, yaitu `Data Balita`.

### 7.2 Normalisasi nama kolom

Nama kolom diubah menjadi huruf kecil, karakter khusus dibersihkan, lalu variasi nama dipetakan ke nama standar. Contoh:

```text
Umur (Bulan)       → umur_bulan
Usia               → umur_bulan
TB                 → tinggi_badan
Berat Badan (kg)   → berat_badan
LK                 → lingkar_kepala
Status Gizi (Label)→ status_gizi
```

Jika fitur penting tidak ditemukan, program menghentikan proses dengan pesan yang menunjukkan kolom hilang dan kolom yang berhasil dibaca.

### 7.3 Konversi numerik

Nilai string dibersihkan dari spasi. Koma desimal diubah menjadi titik, misalnya `78,5` menjadi `78.5`. Nilai yang tidak dapat dikonversi menjadi angka ditandai sebagai tidak valid.

### 7.4 Validasi antropometri

| Fitur | Batas minimum | Batas maksimum |
|---|---:|---:|
| Umur | 0 bulan | 60 bulan |
| Tinggi badan | 30 cm | 130 cm |
| Berat badan | 1 kg | 40 kg |
| Lingkar kepala | 25 cm | 65 cm |

Baris dibuang bila memiliki nilai kosong, kategori tidak dikenal, format tidak valid, atau nilai di luar batas. Training terakhir menemukan seluruh 300 baris valid.

## 8. Pembagian Data dan Standardisasi

### 8.1 Train-test split

Dataset dibagi menggunakan:

```text
Training     = 80%
Testing      = 20%
random_state = 42
stratify     = target
```

Hasil aktual:

| Bagian | Normal | Stunting | Total |
|---|---:|---:|---:|
| Keseluruhan | 215 | 85 | 300 |
| Training | 172 | 68 | 240 |
| Testing | 43 | 17 | 60 |

Stratify mempertahankan perbandingan kelas pada data training dan testing. Jika kelas terlalu sedikit untuk stratify, program menggunakan split non-stratified dan menyimpan pesan fallback.

### 8.2 StandardScaler

Fitur memiliki skala berbeda. Umur dapat bernilai puluhan bulan, tinggi badan puluhan hingga ratusan sentimeter, sedangkan berat badan memiliki rentang lebih kecil. Tanpa standardisasi, fitur berskala besar dapat memberi pengaruh numerik lebih kuat.

Rumus standardisasi:

$$
z = \frac{x - \mu}{\sigma}
$$

Keterangan:

- $x$ adalah nilai asli.
- $\mu$ adalah rata-rata fitur pada data training.
- $\sigma$ adalah standar deviasi fitur pada data training.
- $z$ adalah nilai hasil standardisasi.

Urutan aman:

1. Bagi data menjadi training dan testing.
2. Fit scaler hanya pada `X_train`.
3. Transform `X_train`.
4. Transform `X_test` menggunakan scaler training.
5. Simpan scaler yang sama untuk input prediksi.

Scaler tidak di-fit pada seluruh dataset karena rata-rata dan standar deviasi data testing dapat bocor ke proses training.

## 9. Metode Single Layer Perceptron

### 9.1 Konsep dasar

Perceptron adalah algoritma klasifikasi linear. Setiap fitur memiliki bobot. Model menjumlahkan hasil perkalian fitur dan bobot, menambahkan bias, lalu mengubah nilai tersebut menjadi kelas 0 atau 1.

### 9.2 Net input

$$
net = \mathbf{x} \cdot \mathbf{w} + b
$$

Atau untuk lima fitur:

$$
net = x_1w_1 + x_2w_2 + x_3w_3 + x_4w_4 + x_5w_5 + b
$$

Keterangan:

- $\mathbf{x}$: vektor fitur input.
- $\mathbf{w}$: vektor bobot.
- $b$: bias.
- $net$: nilai aktivasi linear.

### 9.3 Fungsi aktivasi step

$$
\hat{y} =
\begin{cases}
1, & net \ge 0 \\
0, & net < 0
\end{cases}
$$

Nilai 1 berarti Indikasi Stunting dan nilai 0 berarti Gizi Normal.

### 9.4 Perhitungan error

$$
error = y - \hat{y}
$$

- `error = 0`: prediksi benar, bobot tidak diperbarui.
- `error = 1`: target 1 tetapi model memprediksi 0.
- `error = -1`: target 0 tetapi model memprediksi 1.

### 9.5 Pembaruan bobot dan bias

$$
\mathbf{w}_{baru} = \mathbf{w}_{lama} + \eta \times error \times \mathbf{x}
$$

$$
b_{baru} = b_{lama} + \eta \times error
$$

$\eta$ adalah learning rate.

### 9.6 Contoh sederhana

Misalkan:

```text
input x       = [2, 3]
target y      = 0
bobot awal w  = [0, 0]
bias awal     = 0
learning rate = 0.1
```

Perhitungan awal:

```text
net        = (2 × 0) + (3 × 0) + 0 = 0
prediction = 1 karena net >= 0
error      = 0 - 1 = -1
```

Pembaruan:

```text
w1 baru = 0 + 0.1 × (-1) × 2 = -0.2
w2 baru = 0 + 0.1 × (-1) × 3 = -0.3
bias    = 0 + 0.1 × (-1)     = -0.1
```

### 9.7 Training online

Model memproses setiap baris training satu per satu. Setelah setiap prediksi salah, bobot langsung diperbarui. Setelah seluruh baris diproses, satu epoch selesai.

Riwayat setiap epoch menyimpan:

- Nomor epoch.
- Jumlah kesalahan klasifikasi.
- Accuracy training pada epoch tersebut.

### 9.8 Early stopping

Training berhenti jika:

1. Jumlah kesalahan mencapai nol; atau
2. Jumlah kesalahan tidak membaik selama sejumlah epoch sesuai `patience`; atau
3. Model mencapai `max_epochs`.

Parameter training aktual:

| Parameter | Nilai |
|---|---:|
| Learning rate | 0.01 |
| Maksimum epoch | 1000 |
| Patience | 50 |
| Epoch aktual | 75 |
| Alasan berhenti | Tidak ada perbaikan |

Perceptron mungkin tidak mencapai nol kesalahan bila data tidak dapat dipisahkan secara sempurna oleh satu garis atau hyperplane linear.

## 10. Proses Training

```mermaid
sequenceDiagram
    actor Dev as Pengembang
    participant CLI as train.py
    participant MS as ModelService
    participant PP as Preprocessing
    participant SC as StandardScaler
    participant PC as Perceptron
    participant EV as Evaluation
    participant FS as File Model

    Dev->>CLI: python train.py
    CLI->>MS: train(parameter)
    MS->>PP: load_and_preprocess(dataset)
    PP-->>MS: fitur, target, laporan
    MS->>PP: split_dataset(80:20, stratify)
    PP-->>MS: X_train, X_test, y_train, y_test
    MS->>SC: fit_transform(X_train)
    MS->>SC: transform(X_test)
    MS->>PC: fit(X_train_scaled, y_train)
    PC-->>MS: model dan history
    MS->>PC: predict(X_test_scaled)
    MS->>EV: evaluate(y_test, prediction)
    EV-->>MS: metrics
    MS->>FS: simpan model, scaler, metadata
    MS-->>CLI: ringkasan training
    CLI-->>Dev: hasil terminal
```

Urutan detail:

1. `train.py` membaca parameter command line.
2. `ModelService.train()` memasang lock agar dua training tidak berjalan bersamaan.
3. Dataset dibaca dan dibersihkan.
4. Program memastikan data memiliki minimal dua kelas.
5. Data dibagi menjadi training dan testing.
6. Scaler di-fit menggunakan data training.
7. Perceptron dilatih menggunakan data training yang sudah distandardisasi.
8. Model memprediksi data testing.
9. Metrik evaluasi dihitung.
10. Model, scaler, dan metadata disimpan.
11. Ringkasan dicetak ke terminal.

Training dapat dijalankan melalui:

```bash
python train.py
```

Parameter dapat diubah:

```bash
python train.py --learning-rate 0.01 --max-epochs 1000 --patience 50
```

## 11. Evaluasi Model

### 11.1 Confusion matrix

Hasil testing aktual:

| Aktual / Prediksi | Normal | Stunting |
|---|---:|---:|
| Normal | TN = 38 | FP = 5 |
| Stunting | FN = 6 | TP = 11 |

Representasi program:

```json
[
  [38, 5],
  [6, 11]
]
```

### 11.2 Metrik

| Metrik | Nilai |
|---|---:|
| Accuracy | 81,67% |
| Precision | 68,75% |
| Recall | 64,71% |
| F1-score | 66,67% |
| Specificity | 88,37% |

#### Accuracy

$$
Accuracy = \frac{TP + TN}{TP + TN + FP + FN}
$$

Menunjukkan proporsi seluruh prediksi yang benar.

#### Precision

$$
Precision = \frac{TP}{TP + FP}
$$

Menunjukkan berapa banyak prediksi stunting yang memang termasuk kelas stunting pada data testing.

#### Recall

$$
Recall = \frac{TP}{TP + FN}
$$

Menunjukkan berapa banyak data stunting yang berhasil ditemukan. Recall penting untuk skrining awal karena false negative berarti model melewatkan data yang berlabel stunting. Namun, recall ini belum cukup untuk penggunaan klinis.

#### F1-score

$$
F1 = 2 \times \frac{Precision \times Recall}{Precision + Recall}
$$

Menggabungkan precision dan recall dalam satu nilai.

#### Specificity

$$
Specificity = \frac{TN}{TN + FP}
$$

Menunjukkan kemampuan model mengenali kelas normal.

### 11.3 Interpretasi

Model lebih baik mengenali kelas normal daripada menemukan seluruh kelas stunting, terlihat dari specificity 88,37% dan recall 64,71%. Dari 17 data stunting pada testing, 11 ditemukan dan 6 terlewat. Karena dataset tidak seimbang dan tujuan sistem adalah skrining, hasil perlu dibaca melalui beberapa metrik, bukan accuracy saja.

## 12. Penyimpanan Model

Setelah training, sistem menghasilkan tiga artefak:

| File | Isi |
|---|---|
| `perceptron_model.pkl` | Bobot, bias, parameter, dan history Perceptron |
| `scaler.pkl` | Rata-rata dan standar deviasi fitur training |
| `metadata.json` | Metrik, distribusi kelas, parameter, dan laporan preprocessing |

Model dan scaler disimpan dengan joblib. Metadata disimpan sebagai JSON agar mudah dibaca frontend melalui API atau diperiksa manusia.

Penyimpanan menggunakan file temporer, kemudian mengganti file tujuan setelah penulisan sukses. Pendekatan ini mengurangi risiko model aktif menjadi rusak bila proses penulisan gagal di tengah jalan.

## 13. Alur Prediksi

```mermaid
sequenceDiagram
    actor U as Pengguna
    participant F as React Form
    participant AX as Axios
    participant API as FastAPI
    participant PY as Pydantic
    participant MS as ModelService
    participant SC as Scaler
    participant PC as Perceptron

    U->>F: Isi data balita
    F->>F: Validasi client
    F->>AX: predictStunting(data)
    AX->>API: POST /api/predict
    API->>PY: Validasi request
    PY-->>MS: Data valid
    MS->>MS: Encode jenis kelamin
    MS->>SC: transform(fitur)
    SC-->>MS: fitur standar
    MS->>PC: net_input dan step_function
    PC-->>MS: aktivasi dan kelas
    MS-->>API: hasil + disclaimer
    API-->>AX: JSON response
    AX-->>F: Data hasil
    F-->>U: Tampilkan card hasil
```

### 13.1 Request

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

### 13.2 Pemrosesan backend

1. Pydantic memvalidasi nama dan batas setiap nilai.
2. Jenis kelamin diubah menjadi angka.
3. Fitur disusun sesuai urutan saat training.
4. Scaler tersimpan melakukan transformasi.
5. Perceptron menghitung `net_input`.
6. Fungsi step menghasilkan kelas 0 atau 1.
7. Backend membentuk status dan skor keyakinan estimasi.

### 13.3 Skor keyakinan

Perceptron standar tidak menghasilkan probabilitas. Sistem menampilkan skor estimasi menggunakan:

$$
confidence = sigmoid(|net|) \times 100
$$

$$
sigmoid(z) = \frac{1}{1 + e^{-z}}
$$

Nilai ini hanya menunjukkan jarak aktivasi dari batas keputusan setelah transformasi. Nilai tersebut **bukan probabilitas stunting dan bukan probabilitas klinis**.

### 13.4 Contoh response

```json
{
  "nama": "Budi",
  "prediksi": 0,
  "status": "Gizi Normal",
  "nilai_aktivasi": -0.0532,
  "tingkat_keyakinan": 51.33,
  "confidence_note": "Skor keyakinan merupakan transformasi nilai aktivasi, bukan probabilitas klinis.",
  "pesan": "Hasil ini hanya merupakan skrining awal dan bukan diagnosis medis."
}
```

Contoh bergantung pada artefak model yang sedang aktif. Retraining dapat mengubah bobot, aktivasi, dan hasil.

## 14. Backend dan REST API

### 14.1 Endpoint

| Method | Endpoint | Fungsi | Memerlukan model |
|---|---|---|---|
| GET | `/` | Informasi dasar API | Tidak |
| GET | `/api/health` | Status server dan model | Tidak |
| GET | `/api/model/info` | Informasi parameter/model | Ya |
| GET | `/api/model/metrics` | Metrik dan history training | Ya |
| POST | `/api/predict` | Prediksi satu balita | Ya |
| POST | `/api/train` | Melatih ulang model | Tidak |
| GET | `/api/dataset/summary` | Statistik dataset bersih | Tidak |

Dokumentasi interaktif Swagger tersedia di:

```text
http://localhost:8000/docs
```

### 14.2 CORS

Backend mengizinkan akses dari frontend lokal:

```text
http://localhost:5173
http://127.0.0.1:5173
```

Origin dapat diubah melalui environment variable `CORS_ORIGINS`.

### 14.3 Retraining

`POST /api/train` menjalankan pipeline yang sama dengan `python train.py`. ModelService memakai lock non-blocking. Jika training sedang berjalan, request training kedua ditolak agar dua proses tidak menimpa artefak secara bersamaan.

## 15. Frontend

### 15.1 Halaman

| Route | Halaman | Isi |
|---|---|---|
| `/` | Beranda | Tujuan, alur sistem, disclaimer |
| `/prediksi` | Prediksi | Form dan hasil skrining |
| `/evaluasi` | Evaluasi Model | Metrik, matrix, grafik training |
| `/tentang` | Tentang | Stunting, Perceptron, fitur, batasan |

### 15.2 Form prediksi

Frontend memvalidasi input sebelum request dikirim. Tombol Analisis memiliki loading state dan disabled state. Hasil lama dihapus sebelum request baru agar pengguna tidak melihat hasil yang tidak sesuai dengan input terbaru.

### 15.3 Axios service

Base URL berasal dari:

```env
VITE_API_BASE_URL=http://localhost:8000
```

Axios interceptor mengambil `message` dari error backend. Jika backend tidak dapat dijangkau, pengguna menerima pesan yang lebih mudah dipahami.

### 15.4 Evaluasi model

Halaman evaluasi mengambil data dari `/api/model/metrics`, lalu menampilkan:

- Accuracy.
- Precision.
- Recall.
- F1-score.
- Specificity.
- Confusion matrix.
- TP, TN, FP, FN.
- Grafik jumlah kesalahan per epoch.
- Tombol retraining dengan konfirmasi.

## 16. Validasi, Error Handling, dan Logging

### 16.1 Validasi request prediksi

| Field | Aturan |
|---|---|
| Nama | Minimal 2 karakter |
| Umur | 0–60 bulan |
| Jenis kelamin | Laki-laki atau Perempuan |
| Tinggi badan | 30–130 cm |
| Berat badan | 1–40 kg |
| Lingkar kepala | 25–65 cm |

Validasi dilakukan dua kali:

1. Frontend untuk feedback cepat.
2. Backend untuk keamanan dan konsistensi API.

### 16.2 Format error API

```json
{
  "success": false,
  "message": "Pesan error dalam Bahasa Indonesia",
  "detail": "Detail teknis yang aman jika diperlukan"
}
```

Stack trace tidak dikirim ke frontend. Detail penuh tetap dicatat di log server.

### 16.3 Logging

Backend mencatat:

- Server dimulai.
- Dataset dibaca.
- Preprocessing selesai.
- Training dimulai dan selesai.
- Model dimuat.
- Prediksi dilakukan.
- Error penyimpanan atau error tidak terduga.

## 17. Pengujian

Test backend berada di `backend/tests/`.

| Test | Tujuan |
|---|---|
| Update bobot Perceptron | Memastikan rumus pembaruan benar |
| Step function | Memastikan batas `net >= 0` menjadi kelas 1 |
| Encoding gender | Memastikan Perempuan=0 dan Laki-laki=1 |
| Encoding target | Memastikan label menjadi 0 atau 1 |
| Decimal comma | Memastikan `78,5` menjadi `78.5` |
| Anti-leakage | Memastikan fitur hanya berisi lima kolom |
| Evaluasi | Memastikan matrix dan specificity benar |
| Health endpoint | Memastikan API aktif |
| Input invalid | Memastikan HTTP 422 dan error terstruktur |
| Model belum tersedia | Memastikan respons HTTP 503 |

Menjalankan test:

```bash
cd backend
pytest -q
```

## 18. Cara Menjalankan Aplikasi

### 18.1 Backend

```bash
cd stunting-perceptron/backend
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

Install dependency:

```bash
pip install -r requirements.txt
```

Training awal:

```bash
python train.py
```

Jalankan FastAPI:

```bash
uvicorn app.main:app --reload
```

Perintah tersebut berarti:

- `uvicorn`: server ASGI yang menjalankan FastAPI.
- `app.main`: file `app/main.py`.
- `:app`: objek FastAPI bernama `app` di dalam file tersebut.
- `--reload`: server restart otomatis saat kode berubah; cocok untuk development.

### 18.2 Frontend

Buka terminal kedua:

```bash
cd stunting-perceptron/frontend
npm install
npm run dev
```

Akses:

```text
Frontend: http://localhost:5173
Backend:  http://localhost:8000
Swagger:  http://localhost:8000/docs
```

### 18.3 Urutan startup

1. Aktifkan virtual environment backend.
2. Install dependency backend.
3. Jalankan training minimal satu kali.
4. Jalankan Uvicorn.
5. Buka terminal baru.
6. Install dependency frontend.
7. Jalankan Vite.
8. Buka frontend melalui browser.

### 18.4 Troubleshooting

| Masalah | Penyebab umum | Solusi |
|---|---|---|
| Model belum dilatih | Artefak `.pkl` tidak ada | Jalankan `python train.py` |
| Dataset tidak ditemukan | File Excel dipindahkan | Letakkan kembali di `backend/app/data/` |
| Frontend tidak terhubung | Backend mati atau URL salah | Jalankan Uvicorn dan periksa `.env` |
| CORS error | Origin frontend berbeda | Ubah `CORS_ORIGINS` |
| Port digunakan | Aplikasi lain memakai 8000/5173 | Hentikan proses lain atau pilih port baru |
| Module not found | Dependency belum terpasang | Jalankan `pip install -r requirements.txt` atau `npm install` |

## 19. Alur Presentasi atau Demonstrasi

Urutan berikut dapat dipakai saat menjelaskan proyek:

1. Jelaskan tujuan: skrining awal dan pembelajaran, bukan diagnosis.
2. Tunjukkan dataset Excel serta lima fitur yang dipakai.
3. Jelaskan larangan Z-Score TB/U sebagai fitur karena data leakage.
4. Tunjukkan preprocessing dan hasil 300 data valid.
5. Jelaskan split 240 training dan 60 testing.
6. Jelaskan scaler hanya di-fit pada training.
7. Terangkan rumus net input, step function, error, dan update bobot.
8. Tunjukkan parameter training dan early stopping pada epoch 75.
9. Tampilkan confusion matrix dan lima metrik evaluasi.
10. Jalankan backend dan frontend.
11. Isi form prediksi dan tunjukkan request ke API.
12. Jelaskan aktivasi dan skor estimasi bukan probabilitas klinis.
13. Tutup dengan keterbatasan dan disclaimer medis.

## 20. Keterbatasan dan Pengembangan Berikutnya

### 20.1 Keterbatasan

1. Perceptron hanya membentuk batas keputusan linear.
2. Dataset hanya berjumlah 300 data.
3. Distribusi kelas tidak seimbang.
4. Data testing masih berasal dari dataset yang sama.
5. Lima fitur belum mewakili seluruh faktor pertumbuhan balita.
6. Skor keyakinan bukan probabilitas terkalibrasi.
7. Model belum divalidasi untuk penggunaan klinis.

### 20.2 Pengembangan berikutnya

1. Validasi menggunakan dataset eksternal yang representatif.
2. Konsultasi metodologi dengan ahli gizi atau tenaga kesehatan.
3. Gunakan cross-validation untuk evaluasi lebih stabil.
4. Lakukan tuning learning rate, patience, dan strategi urutan sampel.
5. Evaluasi teknik penanganan ketidakseimbangan kelas.
6. Bandingkan Perceptron dengan model lain tanpa mengganti tujuan pembelajaran utama.
7. Tambahkan versioning artefak model dan audit training.
8. Tambahkan monitoring drift bila sistem digunakan pada data baru.

## 21. Glosarium

| Istilah | Arti |
|---|---|
| Fitur | Variabel input yang digunakan model |
| Target/label | Kelas jawaban yang dipelajari model |
| Bobot | Besar pengaruh setiap fitur pada net input |
| Bias | Nilai tambahan yang menggeser batas keputusan |
| Learning rate | Besar langkah perubahan bobot |
| Epoch | Satu putaran memproses seluruh data training |
| Scaler | Transformasi agar fitur memiliki skala sebanding |
| Data leakage | Informasi yang seharusnya tidak diketahui model masuk ke training |
| Accuracy | Proporsi seluruh prediksi benar |
| Precision | Proporsi prediksi positif yang benar |
| Recall | Proporsi data positif yang berhasil ditemukan |
| F1-score | Rata-rata harmonik precision dan recall |
| Specificity | Kemampuan mengenali kelas negatif/normal |
| Confusion matrix | Tabel TP, TN, FP, dan FN |
| True Positive | Stunting diprediksi stunting |
| True Negative | Normal diprediksi normal |
| False Positive | Normal diprediksi stunting |
| False Negative | Stunting diprediksi normal |
| REST API | Antarmuka komunikasi melalui HTTP |
| Artefak model | File hasil training yang digunakan kembali |

---

## Ringkasan Akhir

```mermaid
flowchart LR
    A[300 Data Balita] --> B[Preprocessing]
    B --> C[300 Data Valid]
    C --> D[Split Stratified]
    D --> E[240 Training]
    D --> F[60 Testing]
    E --> G[Fit StandardScaler]
    G --> H[Training Perceptron]
    H --> I[Bobot dan Bias]
    F --> J[Transform dengan Scaler Training]
    I --> K[Prediksi Testing]
    J --> K
    K --> L[Evaluasi 5 Metrik]
    L --> M[Model + Scaler + Metadata]
    M --> N[FastAPI]
    O[Form React] --> N
    N --> P[Hasil Skrining]
```

Sistem mengubah data mentah menjadi model Perceptron melalui pipeline yang menjaga pemisahan training-testing dan mencegah data leakage. Model kemudian digunakan FastAPI untuk melayani frontend React. Semua hasil tetap harus dipahami sebagai skrining awal dan pembelajaran, bukan diagnosis medis.

