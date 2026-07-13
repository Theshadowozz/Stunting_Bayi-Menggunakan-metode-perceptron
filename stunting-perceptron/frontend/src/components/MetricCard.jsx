export default function MetricCard({ label, value, note }) {
  return <article className="card p-5"><p className="eyebrow">{label}</p><p className="mt-2 font-display text-4xl text-teal-900">{value}</p>{note && <p className="mt-2 text-sm text-ink/60">{note}</p>}</article>
}
