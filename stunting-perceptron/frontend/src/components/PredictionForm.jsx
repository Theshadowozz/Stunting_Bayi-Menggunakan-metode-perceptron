import { RotateCcw, ScanLine } from 'lucide-react'
import { useState } from 'react'
import LoadingSpinner from './LoadingSpinner'

const initial = { nama: '', umur_bulan: '', jenis_kelamin: '', tinggi_badan: '', berat_badan: '', lingkar_kepala: '' }
const fields = [
  ['nama', 'Nama balita', 'Contoh: Budi', ''],
  ['umur_bulan', 'Umur', 'Contoh: 24', 'bulan'],
  ['tinggi_badan', 'Tinggi badan', 'Contoh: 78.5', 'cm'],
  ['berat_badan', 'Berat badan', 'Contoh: 9.2', 'kg'],
  ['lingkar_kepala', 'Lingkar kepala', 'Contoh: 45.0', 'cm'],
]

function validate(data) {
  const errors = {}
  if (data.nama.trim().length < 2) errors.nama = 'Nama minimal 2 karakter.'
  const ranges = { umur_bulan: [0, 60], tinggi_badan: [30, 130], berat_badan: [1, 40], lingkar_kepala: [25, 65] }
  Object.entries(ranges).forEach(([key, [min, max]]) => {
    const value = Number(data[key])
    if (data[key] === '' || Number.isNaN(value) || value < min || value > max) errors[key] = `Nilai harus antara ${min} dan ${max}.`
  })
  if (!['Laki-laki', 'Perempuan'].includes(data.jenis_kelamin)) errors.jenis_kelamin = 'Pilih jenis kelamin.'
  return errors
}

export default function PredictionForm({ onSubmit, loading, onReset }) {
  const [data, setData] = useState(initial)
  const [errors, setErrors] = useState({})
  const update = (event) => setData({ ...data, [event.target.name]: event.target.value })
  const submit = (event) => {
    event.preventDefault()
    const nextErrors = validate(data)
    setErrors(nextErrors)
    if (Object.keys(nextErrors).length) return
    onSubmit({ ...data, umur_bulan: Number(data.umur_bulan), tinggi_badan: Number(data.tinggi_badan), berat_badan: Number(data.berat_badan), lingkar_kepala: Number(data.lingkar_kepala) })
  }
  const reset = () => { setData(initial); setErrors({}); onReset() }
  return <form className="card p-6 sm:p-8" onSubmit={submit} noValidate>
    <div className="grid gap-5 sm:grid-cols-2">
      {fields.map(([name, label, placeholder, unit], index) => <label key={name} className={index === 0 ? 'sm:col-span-2' : ''}>
        <span className="field-label">{label}{unit && <small>{unit}</small>}</span>
        <input className={`field ${errors[name] ? 'field-error' : ''}`} name={name} value={data[name]} onChange={update} placeholder={placeholder} type={name === 'nama' ? 'text' : 'number'} step="any" aria-invalid={Boolean(errors[name])} />
        {errors[name] && <span className="error-text">{errors[name]}</span>}
      </label>)}
      <label><span className="field-label">Jenis kelamin</span><select className={`field ${errors.jenis_kelamin ? 'field-error' : ''}`} name="jenis_kelamin" value={data.jenis_kelamin} onChange={update}><option value="">Pilih jenis kelamin</option><option>Laki-laki</option><option>Perempuan</option></select>{errors.jenis_kelamin && <span className="error-text">{errors.jenis_kelamin}</span>}</label>
    </div>
    <div className="mt-7 flex flex-col gap-3 sm:flex-row"><button className="button-primary flex-1" disabled={loading}>{loading ? <LoadingSpinner label="Menganalisis..." /> : <><ScanLine size={18} />Analisis Data</>}</button><button className="button-secondary" type="button" onClick={reset} disabled={loading}><RotateCcw size={18} />Reset</button></div>
  </form>
}
