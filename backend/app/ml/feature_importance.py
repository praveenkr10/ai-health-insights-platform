from pathlib import Path

import joblib


NUMERIC_FEATURES = [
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


def load_model(model_path: Path):
    if not model_path.exists():
        raise FileNotFoundError(
            f"Model not found at {model_path}. "
            "Run train_model.py first."
        )

    return joblib.load(model_path)


def get_feature_names(model_pipeline) -> list[str]:
    preprocessor = model_pipeline.named_steps["preprocessor"]

    categorical_transformer = preprocessor.named_transformers_["categorical"]

    categorical_features = categorical_transformer.get_feature_names_out(
        ["symptom_name"]
    ).tolist()

    return categorical_features + NUMERIC_FEATURES


def get_feature_importance(model_path: Path, top_n: int = 10) -> dict:
    model_pipeline = load_model(model_path)

    model = model_pipeline.named_steps["model"]
    feature_names = get_feature_names(model_pipeline)

    importances = model.feature_importances_

    feature_importance_pairs = []

    for feature_name, importance in zip(feature_names, importances):
        feature_importance_pairs.append(
            {
                "feature": feature_name,
                "importance": round(float(importance), 4)
            }
        )

    sorted_features = sorted(
        feature_importance_pairs,
        key=lambda item: item["importance"],
        reverse=True
    )

    return {
        "model_name": model.__class__.__name__,
        "top_features": sorted_features[:top_n]
    }


def main():
    model_path = Path("app/ml/saved_models/symptom_risk_model.joblib")
    result = get_feature_importance(model_path=model_path, top_n=10)

    print(result)


if __name__ == "__main__":
    main()
