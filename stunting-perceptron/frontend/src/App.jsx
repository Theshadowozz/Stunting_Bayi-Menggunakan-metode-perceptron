import { Route, Routes } from 'react-router-dom'
import Navbar from './components/Navbar'
import AboutPage from './pages/AboutPage'
import HomePage from './pages/HomePage'
import ModelEvaluationPage from './pages/ModelEvaluationPage'
import PredictionPage from './pages/PredictionPage'

export default function App() {
  return <div className="min-h-screen"><Navbar /><Routes><Route path="/" element={<HomePage />} /><Route path="/prediksi" element={<PredictionPage />} /><Route path="/evaluasi" element={<ModelEvaluationPage />} /><Route path="/tentang" element={<AboutPage />} /><Route path="*" element={<HomePage />} /></Routes><footer className="border-t border-teal-900/10 py-8"><div className="page-shell flex flex-col justify-between gap-2 text-sm text-ink/55 sm:flex-row"><p>© 2026 Skrining Tumbuh · Proyek pembelajaran</p><p>Bukan diagnosis medis</p></div></footer></div>
}
