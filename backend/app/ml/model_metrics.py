import json
from pathlib import Path


def load_model_metrics(metrics_path: Path) -> dict:
    if not metrics_path.exists():
        raise FileNotFoundError(
            f"Model metrics file not found at {metrics_path}. "
            "Run app/ml/train_model.py first."
        )

    with metrics_path.open("r") as file:
        metrics = json.load(file)

    return metrics


def get_model_metrics_summary(metrics_path: Path) -> dict:
    metrics = load_model_metrics(metrics_path)

    return {
        "model_type": "RandomForestClassifier",
        "dataset_type": "Synthetic health data",
        "accuracy": metrics.get("accuracy"),
        "precision": metrics.get("precision"),
        "recall": metrics.get("recall"),
        "f1_score": metrics.get("f1_score"),
        "roc_auc": metrics.get("roc_auc"),
        "note": (
            "This model is trained on synthetic data for demonstration and "
            "portfolio purposes. Predictions are correlation-based and are not "
            "medical diagnosis."
        )
    }
