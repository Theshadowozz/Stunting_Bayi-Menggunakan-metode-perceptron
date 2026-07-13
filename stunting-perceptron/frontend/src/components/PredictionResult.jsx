import { AlertTriangle, CheckCircle2 } from 'lucide-react'

export default function PredictionResult({ result }) {
  if (!result) return null
  const risky = result.prediksi === 1
  return <section className={`result-card ${risky ? 'result-risk' : 'result-normal'}`} aria-live="polite">
    <div className="flex items-start gap-4">
      <span className="mt-1">{risky ? <AlertTriangle size={30} /> : <CheckCircle2 size={30} />}</span>
      <div className="min-w-0 flex-1">
        <p className="eyebrow">Hasil skrining untuk {result.nama}</p>
        <h2 className="mt-2 font-display text-3xl">{result.status}</h2>
        <div className="mt-6 grid gap-3 sm:grid-cols-2">
          <div className="rounded-2xl bg-white/70 p-4"><span className="text-sm opacity-70">Skor keyakinan estimasi</span><strong className="mt-1 block text-2xl">{result.tingkat_keyakinan}%</strong></div>
          <div className="rounded-2xl bg-white/70 p-4"><span className="text-sm opacity-70">Nilai aktivasi</span><strong className="mt-1 block text-2xl">{result.nilai_aktivasi}</strong></div>
        </div>
        <p className="mt-5 text-sm leading-6">{result.confidence_note}</p>
        <p className="mt-3 border-t border-current/15 pt-4 font-semibold">{result.pesan}</p>
      </div>
    </div>
  </section>
}
