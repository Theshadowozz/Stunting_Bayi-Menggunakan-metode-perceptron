from __future__ import annotations

from typing import Any

import numpy as np
from numpy.typing import ArrayLike


def _safe_divide(numerator: int, denominator: int) -> float:
    return float(numerator / denominator) if denominator else 0.0


def evaluate_binary_classification(y_true: ArrayLike, y_pred: ArrayLike) -> dict[str, Any]:
    """Hitung metrik dengan kelas stunting (1) sebagai positive class."""
    actual = np.asarray(y_true, dtype=int)
    predicted = np.asarray(y_pred, dtype=int)
    if actual.shape != predicted.shape or actual.size == 0:
        raise ValueError("Target aktual dan prediksi harus berukuran sama dan tidak kosong.")

    tp = int(np.sum((actual == 1) & (predicted == 1)))
    tn = int(np.sum((actual == 0) & (predicted == 0)))
    fp = int(np.sum((actual == 0) & (predicted == 1)))
    fn = int(np.sum((actual == 1) & (predicted == 0)))
    precision = _safe_divide(tp, tp + fp)
    recall = _safe_divide(tp, tp + fn)

    return {
        "accuracy": round(_safe_divide(tp + tn, actual.size), 6),
        "precision": round(precision, 6),
        "recall": round(recall, 6),
        "f1_score": round(_safe_divide(2 * precision * recall, precision + recall), 6),
        "specificity": round(_safe_divide(tn, tn + fp), 6),
        "confusion_matrix": [[tn, fp], [fn, tp]],
        "true_positive": tp,
        "true_negative": tn,
        "false_positive": fp,
        "false_negative": fn,
    }
