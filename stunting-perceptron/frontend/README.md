# Frontend Skrining Stunting

React + Vite + Tailwind CSS untuk antarmuka skrining, evaluasi model, dan penjelasan metodologi.

## Menjalankan

```bash
cd frontend
npm install
npm run dev
```

Salin `.env.example` menjadi `.env` bila backend memakai URL berbeda:

```env
VITE_API_BASE_URL=http://localhost:8000
```

## Build produksi

```bash
npm run build
npm run preview
```

## Halaman

- `/` — beranda dan alur sistem
- `/prediksi` — form dan hasil skrining
- `/evaluasi` — metrik, confusion matrix, dan grafik error epoch
- `/tentang` — metodologi, fitur, keterbatasan, disclaimer

Backend harus aktif agar prediksi dan evaluasi dapat dimuat. Pesan error backend ditampilkan melalui interceptor Axios.
