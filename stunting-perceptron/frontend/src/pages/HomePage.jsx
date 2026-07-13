import { ArrowRight, BrainCircuit, ClipboardCheck, Database, HeartPulse } from 'lucide-react'
import { Link } from 'react-router-dom'

const flow = [[Database, 'Data Balita'], [ClipboardCheck, 'Preprocessing'], [BrainCircuit, 'Perceptron'], [HeartPulse, 'Hasil Skrining']]

export default function HomePage() {
  return <main>
    <section className="page-shell hero-grid py-16 sm:py-24">
      <div className="reveal"><p className="eyebrow">Pembelajaran mesin · Kesehatan balita</p><h1 className="hero-title">Kenali risiko tumbuh, <em>lebih awal.</em></h1><p className="mt-6 max-w-xl text-lg leading-8 text-ink/70">Klasifikasi awal menggunakan metode Single Layer Perceptron dari lima data antropometri balita. Cepat, transparan, dan dirancang sebagai alat pembelajaran.</p><Link className="button-primary mt-8 w-fit" to="/prediksi">Mulai Prediksi <ArrowRight size={18} /></Link></div>
      <div className="relative reveal reveal-delay"><div className="hero-orbit"><span>5</span><p>fitur antropometri<br />tanpa kebocoran label</p></div><div className="absolute -bottom-5 left-2 rounded-2xl border border-teal-900/10 bg-white p-4 shadow-card sm:left-8"><p className="text-sm text-ink/60">Metode model</p><strong className="font-display text-xl text-teal-900">Single Layer Perceptron</strong></div></div>
    </section>
    <section className="page-shell py-14"><div className="section-heading"><p className="eyebrow">Alur sistem</p><h2>Dari pengukuran menuju skrining</h2></div><div className="mt-9 grid gap-3 md:grid-cols-4">{flow.map(([Icon, label], index) => <article className="flow-card" key={label}><span className="flow-number">0{index + 1}</span><Icon /><strong>{label}</strong>{index < 3 && <ArrowRight className="flow-arrow" />}</article>)}</div></section>
    <section className="page-shell pb-20"><div className="disclaimer"><HeartPulse /><div><strong>Penting untuk dipahami</strong><p>Hasil sistem hanya skrining awal dan pembelajaran. Bukan diagnosis medis serta tidak menggantikan pemeriksaan dokter, ahli gizi, posyandu, puskesmas, atau tenaga kesehatan.</p></div></div></section>
  </main>
}
