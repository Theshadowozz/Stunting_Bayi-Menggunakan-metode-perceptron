export default function ConfusionMatrix({ matrix }) {
  if (!matrix?.length) return null
  const [[tn, fp], [fn, tp]] = matrix
  return <div className="overflow-x-auto">
    <div className="mx-auto grid min-w-[340px] max-w-lg grid-cols-[110px_repeat(2,1fr)] gap-2 text-center text-sm">
      <div /><div className="matrix-label">Prediksi Normal</div><div className="matrix-label">Prediksi Stunting</div>
      <div className="matrix-label grid place-items-center">Aktual Normal</div><div className="matrix-cell bg-teal-100"><strong>{tn}</strong><span>True Negative</span></div><div className="matrix-cell bg-risk-50"><strong>{fp}</strong><span>False Positive</span></div>
      <div className="matrix-label grid place-items-center">Aktual Stunting</div><div className="matrix-cell bg-risk-50"><strong>{fn}</strong><span>False Negative</span></div><div className="matrix-cell bg-teal-100"><strong>{tp}</strong><span>True Positive</span></div>
    </div>
  </div>
}
