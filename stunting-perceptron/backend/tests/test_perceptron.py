import numpy as np

from app.services.perceptron import Perceptron


def test_update_bobot_perceptron() -> None:
    model = Perceptron(learning_rate=0.1, max_epochs=1, patience=1)
    model.fit(np.array([[2.0, 3.0]]), np.array([0]))
    np.testing.assert_allclose(model.weights, [-0.2, -0.3])
    assert model.bias == -0.1
    assert model.history[0]["jumlah_kesalahan"] == 1


def test_step_function() -> None:
    assert Perceptron.step_function(-0.01) == 0
    assert Perceptron.step_function(0) == 1
