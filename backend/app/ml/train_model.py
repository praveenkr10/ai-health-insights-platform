import argparse
import json
from pathlib import Path

import joblib
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    f1_score,
    precision_score,
    recall_score,
    roc_auc_score
)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler


FEATURE_COLUMNS = [
    "symptom_name",
    "sleep_hours",
    "sleep_quality",
    "stress_level",
    "water_intake_litres",
    "screen_time_hours",
    "caffeine_cups",
    "exercise_minutes",
    "work_hours",
    "travel_minutes"
]

TARGET_COLUMN = "symptom_occurred"


def load_dataset(csv_path: Path) -> pd.DataFrame:
    if not csv_path.exists():
        raise FileNotFoundError(
            f"Dataset not found at {csv_path}. "
            "Run generate_synthetic_data.py first."
        )

    data = pd.read_csv(csv_path)

    missing_columns = [
        column
        for column in FEATURE_COLUMNS + [TARGET_COLUMN]
        if column not in data.columns
    ]

    if missing_columns:
        raise ValueError(f"Missing required columns: {missing_columns}")

    return data


def build_model_pipeline() -> Pipeline:
    categorical_features = ["symptom_name"]

    numeric_features = [
        "sleep_hours",
        "sleep_quality",
        "stress_level",
        "water_intake_litres",
        "screen_time_hours",
        "caffeine_cups",
        "exercise_minutes",
        "work_hours",
        "travel_minutes"
    ]

    preprocessor = ColumnTransformer(
        transformers=[
            (
                "categorical",
                OneHotEncoder(handle_unknown="ignore"),
                categorical_features
            ),
            (
                "numeric",
                StandardScaler(),
                numeric_features
            )
        ]
    )

    model = RandomForestClassifier(
        n_estimators=200,
        max_depth=12,
        random_state=42,
        class_weight="balanced"
    )

    pipeline = Pipeline(
        steps=[
            ("preprocessor", preprocessor),
            ("model", model)
        ]
    )

    return pipeline


def train_model(data: pd.DataFrame):
    X = data[FEATURE_COLUMNS]
    y = data[TARGET_COLUMN]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )

    pipeline = build_model_pipeline()
    pipeline.fit(X_train, y_train)

    y_pred = pipeline.predict(X_test)
    y_prob = pipeline.predict_proba(X_test)[:, 1]

    metrics = {
        "accuracy": round(accuracy_score(y_test, y_pred), 4),
        "precision": round(precision_score(y_test, y_pred), 4),
        "recall": round(recall_score(y_test, y_pred), 4),
        "f1_score": round(f1_score(y_test, y_pred), 4),
        "roc_auc": round(roc_auc_score(y_test, y_prob), 4),
        "classification_report": classification_report(
            y_test,
            y_pred,
            output_dict=True
        )
    }

    return pipeline, metrics


def save_outputs(model, metrics: dict, model_path: Path, metrics_path: Path):
    model_path.parent.mkdir(parents=True, exist_ok=True)

    joblib.dump(model, model_path)

    with metrics_path.open("w") as file:
        json.dump(metrics, file, indent=4)


def main():
    parser = argparse.ArgumentParser(
        description="Train symptom risk prediction model."
    )

    parser.add_argument(
        "--data",
        type=str,
        default="app/ml/data/synthetic_health_data.csv",
        help="Path to synthetic health dataset."
    )

    parser.add_argument(
        "--model-output",
        type=str,
        default="app/ml/saved_models/symptom_risk_model.joblib",
        help="Path to save trained model."
    )

    parser.add_argument(
        "--metrics-output",
        type=str,
        default="app/ml/saved_models/model_metrics.json",
        help="Path to save model metrics."
    )

    args = parser.parse_args()

    data_path = Path(args.data)
    model_path = Path(args.model_output)
    metrics_path = Path(args.metrics_output)

    data = load_dataset(data_path)
    model, metrics = train_model(data)
    save_outputs(model, metrics, model_path, metrics_path)

    print("Model training complete.")
    print(f"Rows used: {len(data)}")
    print(f"Model saved to: {model_path}")
    print(f"Metrics saved to: {metrics_path}")
    print()
    print("Key Metrics:")
    print(f"Accuracy:  {metrics['accuracy']}")
    print(f"Precision: {metrics['precision']}")
    print(f"Recall:    {metrics['recall']}")
    print(f"F1 Score:  {metrics['f1_score']}")
    print(f"ROC AUC:   {metrics['roc_auc']}")


if __name__ == "__main__":
    main()
