from app.services.evaluation import evaluate_binary_classification


def test_evaluation_binary() -> None:
    metrics = evaluate_binary_classification([0, 0, 1, 1], [0, 1, 1, 0])
    assert metrics["confusion_matrix"] == [[1, 1], [1, 1]]
    assert metrics["specificity"] == 0.5
    assert metrics["recall"] == 0.5
