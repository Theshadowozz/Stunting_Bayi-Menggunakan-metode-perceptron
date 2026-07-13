import { AlertCircle, RefreshCw } from 'lucide-react'
import { useEffect, useState } from 'react'
import { CartesianGrid, Legend, Line, LineChart, ResponsiveContainer, Tooltip, XAxis, YAxis } from 'recharts'
import ConfusionMatrix from '../components/ConfusionMatrix'
import LoadingSpinner from '../components/LoadingSpinner'
import MetricCard from '../components/MetricCard'
import { getModelMetrics, trainModel } from '../services/api'

const percent = (value) => `${((value || 0) * 100).toFixed(1)}%`

export default function ModelEvaluationPage() {
  const [metrics, setMetrics] = useState(null); const [loading, setLoading] = useState(true); const [error, setError] = useState(''); const [training, setTraining] = useState(false)
  const load = async () => { setLoading(true); setError(''); try { setMetrics(await getModelMetrics()) } catch (e) { setError(e.message) } finally { setLoading(false) } }
  useEffect(() => { load() }, [])
  const retrain = async () => { if (!window.confirm('Latih ulang model menggunakan dataset saat ini? Artefak model aktif akan diperbarui setelah training berhasil.')) return; setTraining(true); try { await trainModel(); await load() } catch (e) { setError(e.message) } finally { setTraining(false) } }
  if (loading) return <main className="page-shell grid min-h-[60vh] place-items-center"><LoadingSpinner /></main>
  if (error && !metrics) return <main className="page-shell py-20"><div className="empty-state"><AlertCircle /><h1>Evaluasi belum tersedia</h1><p>{error}</p><button className="button-primary" onClick={retrain} disabled={training}>{training ? <LoadingSpinner label="Melatih..." /> : 'Latih Model'}</button></div></main>
  const cards = [['Accuracy', metrics.accuracy], ['Precision', metrics.precision], ['Recall', metrics.recall], ['F1-score', metrics.f1_score], ['Specificity', metrics.specificity]]
  return <main className="page-shell py-12 sm:py-16"><div className="flex flex-col justify-between gap-5 sm:flex-row sm:items-end"><div className="section-heading"><p className="eyebrow">Kinerja model</p><h1>Evaluasi Single Layer Perceptron</h1><p>Metrik dihitung pada 20% data testing yang tidak digunakan untuk fit scaler atau model.</p></div><button className="button-secondary shrink-0" onClick={retrain} disabled={training}>{training ? <LoadingSpinner label="Melatih..." /> : <><RefreshCw size={17} />Latih Ulang</>}</button></div>{error && <div className="notice notice-error">{error}</div>}
    <div className="mt-9 grid gap-4 sm:grid-cols-2 lg:grid-cols-5">{cards.map(([label, value]) => <MetricCard key={label} label={label} value={percent(value)} />)}</div>
    <div className="mt-8 grid gap-6 lg:grid-cols-2"><section className="card p-6"><h2 className="card-title">Confusion matrix</h2><p className="card-copy">Baris menunjukkan kelas aktual, kolom menunjukkan hasil prediksi.</p><div className="mt-6"><ConfusionMatrix matrix={metrics.confusion_matrix} /></div></section><section className="card p-6"><h2 className="card-title">Kesalahan per epoch</h2><p className="card-copy">Penurunan kesalahan menunjukkan proses belajar bobot model.</p><div className="mt-5 h-72"><ResponsiveContainer width="100%" height="100%"><LineChart data={metrics.training_history || []} margin={{ top: 5, right: 10, bottom: 5, left: -15 }}><CartesianGrid strokeDasharray="4 4" stroke="#d5eee5" /><XAxis dataKey="epoch" stroke="#526d67" /><YAxis allowDecimals={false} stroke="#526d67" /><Tooltip contentStyle={{ borderRadius: 14, borderColor: '#d5eee5' }} /><Legend /><Line type="monotone" dataKey="jumlah_kesalahan" name="Jumlah kesalahan" stroke="#16866f" strokeWidth={3} dot={false} /></LineChart></ResponsiveContainer></div></section></div>
    <div className="mt-6 grid gap-6 lg:grid-cols-[1.25fr_.75fr]"><section className="card p-6"><h2 className="card-title">Cara membaca metrik</h2><div className="prose-grid"><p><strong>Precision</strong> menunjukkan proporsi prediksi stunting yang benar.</p><p><strong>Recall</strong> menunjukkan proporsi balita stunting yang berhasil ditemukan. Recall penting untuk skrining awal karena false negative dapat melewatkan indikasi risiko.</p><p><strong>F1-score</strong> menyeimbangkan precision dan recall.</p><p><strong>Confusion matrix</strong> merinci prediksi benar dan salah untuk kedua kelas.</p></div></section><section className="card p-6"><h2 className="card-title">Rincian prediksi</h2><dl className="detail-list"><div><dt>True Positive</dt><dd>{metrics.true_positive}</dd></div><div><dt>True Negative</dt><dd>{metrics.true_negative}</dd></div><div><dt>False Positive</dt><dd>{metrics.false_positive}</dd></div><div><dt>False Negative</dt><dd>{metrics.false_negative}</dd></div></dl></section></div>
  </main>
}
