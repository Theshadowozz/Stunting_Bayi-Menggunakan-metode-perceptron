import { useState } from 'react'
import PredictionForm from '../components/PredictionForm'
import PredictionResult from '../components/PredictionResult'
import { predictStunting } from '../services/api'

export default function PredictionPage() {
  const [result, setResult] = useState(null)
  const [loading, setLoading] = useState(false)
  const [notice, setNotice] = useState(null)
  const submit = async (data) => {
    setLoading(true); setNotice(null); setResult(null)
    try { setResult(await predictStunting(data)); setNotice({ type: 'success', text: 'Analisis selesai.' }) }
    catch (error) { setNotice({ type: 'error', text: error.message }) }
    finally { setLoading(false) }
  }
  return <main className="page-shell py-12 sm:py-16"><div className="mx-auto max-w-3xl"><div className="section-heading text-center"><p className="eyebrow">Skrining baru</p><h1>Masukkan data pengukuran balita</h1><p>Pastikan data berasal dari pengukuran terbaru dan menggunakan satuan yang sesuai.</p></div>{notice && <div className={`notice notice-${notice.type}`} role="alert">{notice.text}</div>}<div className="mt-8"><PredictionForm onSubmit={submit} loading={loading} onReset={() => { setResult(null); setNotice(null) }} /></div><div className="mt-6"><PredictionResult result={result} /></div></div></main>
}
