from __future__ import annotations

from typing import Any

import numpy as np
from numpy.typing import ArrayLike, NDArray


class Perceptron:
    """Single Layer Perceptron biner dengan pembaruan bobot online."""

    def __init__(
        self,
        learning_rate: float = 0.01,
        max_epochs: int = 1000,
        patience: int = 50,
    ) -> None:
        if learning_rate <= 0:
            raise ValueError("Learning rate harus lebih besar dari 0.")
        if max_epochs <= 0 or patience <= 0:
            raise ValueError("Max epochs dan patience harus lebih besar dari 0.")
        self.learning_rate = learning_rate
        self.max_epochs = max_epochs
        self.patience = patience
        self.weights: NDArray[np.float64] | None = None
        self.bias = 0.0
        self.history: list[dict[str, float | int]] = []
        self.epochs_trained = 0
        self.stop_reason = "max_epochs"

    def net_input(self, x: ArrayLike) -> NDArray[np.float64] | float:
        if self.weights is None:
            raise RuntimeError("Model belum dilatih.")
        values = np.asarray(x, dtype=float)
        result = np.dot(values, self.weights) + self.bias
        return float(result) if np.ndim(result) == 0 else result

    @staticmethod
    def step_function(net: ArrayLike | float) -> NDArray[np.int64] | int:
        result = (np.asarray(net) >= 0).astype(int)
        return int(result) if result.ndim == 0 else result

    def fit(self, x: ArrayLike, y: ArrayLike) -> "Perceptron":
        features = np.asarray(x, dtype=float)
        targets = np.asarray(y, dtype=int)
        if features.ndim != 2 or len(features) == 0:
            raise ValueError("Data training harus berupa matriks dua dimensi yang tidak kosong.")
        if len(features) != len(targets):
            raise ValueError("Jumlah fitur dan target harus sama.")
        if not set(np.unique(targets)).issubset({0, 1}):
            raise ValueError("Target Perceptron hanya boleh bernilai 0 atau 1.")

        self.weights = np.zeros(features.shape[1], dtype=float)
        self.bias = 0.0
        self.history = []
        best_errors = len(targets) + 1
        epochs_without_improvement = 0

        for epoch in range(1, self.max_epochs + 1):
            errors = 0
            for sample, target in zip(features, targets):
                prediction = self.predict_one(sample)
                error = int(target) - prediction
                if error != 0:
                    self.weights += self.learning_rate * error * sample
                    self.bias += self.learning_rate * error
                    errors += 1

            accuracy = (len(targets) - errors) / len(targets)
            self.history.append(
                {"epoch": epoch, "jumlah_kesalahan": errors, "akurasi_training": round(accuracy, 6)}
            )
            self.epochs_trained = epoch

            if errors == 0:
                self.stop_reason = "konvergen"
                break
            if errors < best_errors:
                best_errors = errors
                epochs_without_improvement = 0
            else:
                epochs_without_improvement += 1
            if epochs_without_improvement >= self.patience:
                self.stop_reason = "tidak_ada_perbaikan"
                break
        return self

    def predict(self, x: ArrayLike) -> NDArray[np.int64]:
        return np.asarray(self.step_function(self.net_input(x)), dtype=int)

    def predict_one(self, x: ArrayLike) -> int:
        return int(self.step_function(self.net_input(x)))

    def get_params(self) -> dict[str, Any]:
        return {
            "learning_rate": self.learning_rate,
            "max_epochs": self.max_epochs,
            "patience": self.patience,
            "epochs_trained": self.epochs_trained,
            "stop_reason": self.stop_reason,
        }
