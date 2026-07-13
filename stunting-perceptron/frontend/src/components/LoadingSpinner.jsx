export default function LoadingSpinner({ label = 'Memuat data...' }) {
  return <span className="inline-flex items-center gap-2" role="status"><span className="size-4 animate-spin rounded-full border-2 border-current border-r-transparent" />{label}</span>
}
