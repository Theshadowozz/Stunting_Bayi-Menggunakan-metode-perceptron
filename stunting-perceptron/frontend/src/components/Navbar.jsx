import { Menu, Sprout, X } from 'lucide-react'
import { useState } from 'react'
import { NavLink } from 'react-router-dom'

const links = [
  ['/', 'Beranda'], ['/prediksi', 'Prediksi'], ['/evaluasi', 'Evaluasi Model'], ['/tentang', 'Tentang'],
]

export default function Navbar() {
  const [open, setOpen] = useState(false)
  const navClass = ({ isActive }) => `nav-link ${isActive ? 'nav-link-active' : ''}`
  return (
    <header className="sticky top-0 z-50 border-b border-teal-900/10 bg-cream/90 backdrop-blur-xl">
      <div className="page-shell flex h-18 items-center justify-between py-3">
        <NavLink to="/" className="flex items-center gap-3" onClick={() => setOpen(false)}>
          <span className="grid size-10 place-items-center rounded-full bg-teal-600 text-white"><Sprout size={21} /></span>
          <span><strong className="block font-display text-lg leading-none text-teal-900">Skrining Tumbuh</strong><small className="text-xs text-ink/60">Perceptron untuk balita</small></span>
        </NavLink>
        <nav className="hidden items-center gap-1 md:flex" aria-label="Navigasi utama">
          {links.map(([to, label]) => <NavLink key={to} to={to} end={to === '/'} className={navClass}>{label}</NavLink>)}
        </nav>
        <button className="icon-button md:hidden" onClick={() => setOpen(!open)} aria-expanded={open} aria-label="Buka navigasi">
          {open ? <X /> : <Menu />}
        </button>
      </div>
      {open && <nav className="page-shell grid gap-1 border-t border-teal-900/10 py-3 md:hidden">
        {links.map(([to, label]) => <NavLink key={to} to={to} end={to === '/'} className={navClass} onClick={() => setOpen(false)}>{label}</NavLink>)}
      </nav>}
    </header>
  )
}
