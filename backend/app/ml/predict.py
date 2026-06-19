import argparse
import json
from pathlib import Path

import joblib
import pandas as pd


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


def load_model(model_path: Path):
    if not model_path.exists():
        raise FileNotFoundError(
            f"Model not found at {model_path}. "
            "Run train_model.py first."
        )

    return joblib.load(model_path)


def get_risk_level(probability: float) -> str:
    if probability >= 0.7:
        return "High"
    elif probability >= 0.4:
        return "Medium"
    return "Low"


def get_top_risk_factors(input_data: dict) -> list[dict]:
    risk_factors = []

    if input_data["sleep_hours"] < 6:
        risk_factors.append({
            "factor": "Low sleep",
            "value": input_data["sleep_hours"],
            "reason": "Sleep is below 6 hours"
        })

    if input_data["sleep_quality"] <= 2:
        risk_factors.append({
            "factor": "Poor sleep quality",
            "value": input_data["sleep_quality"],
            "reason": "Sleep quality is rated 2 or lower"
        })

    if input_data["stress_level"] >= 7:
        risk_factors.append({
            "factor": "High stress",
            "value": input_data["stress_level"],
            "reason": "Stress level is 7 or higher"
        })

    if input_data["water_intake_litres"] <= 1.5:
        risk_factors.append({
            "factor": "Low water intake",
            "value": input_data["water_intake_litres"],
            "reason": "Water intake is 1.5 litres or lower"
        })

    if input_data["screen_time_hours"] >= 8:
        risk_factors.append({
            "factor": "High screen time",
            "value": input_data["screen_time_hours"],
            "reason": "Screen time is 8 hours or higher"
        })

    if input_data["caffeine_cups"] >= 3:
        risk_factors.append({
            "factor": "High caffeine intake",
            "value": input_data["caffeine_cups"],
            "reason": "Caffeine intake is 3 cups or higher"
        })

    if input_data["exercise_minutes"] == 0:
        risk_factors.append({
            "factor": "No exercise",
            "value": input_data["exercise_minutes"],
            "reason": "No exercise was logged"
        })

    if input_data["work_hours"] >= 8:
        risk_factors.append({
            "factor": "Long work hours",
            "value": input_data["work_hours"],
            "reason": "Work hours are 8 or higher"
        })

    if input_data["travel_minutes"] >= 60:
        risk_factors.append({
            "factor": "Long travel time",
            "value": input_data["travel_minutes"],
            "reason": "Travel time is 60 minutes or higher"
        })

    return risk_factors


def generate_explanation(input_data: dict, probability: float) -> str:
    risk_level = get_risk_level(probability)
    risk_factors = get_top_risk_factors(input_data)

    if not risk_factors:
        return (
            f"The predicted risk is {risk_level}. "
            "No major lifestyle risk factors were detected from the provided input. "
            "This is a correlation-based ML prediction, not a medical diagnosis."
        )

    factor_names = [
        factor["factor"].lower()
        for factor in risk_factors
    ]

    factors_text = ", ".join(factor_names)

    return (
        f"The predicted risk is {risk_level}. "
        f"The main contributing factors appear to be: {factors_text}. "
        "This is a correlation-based ML prediction, not a medical diagnosis."
    )


def predict_symptom_risk(input_data: dict, model_path: Path) -> dict:
    model = load_model(model_path)

    input_df = pd.DataFrame([input_data], columns=FEATURE_COLUMNS)

    probability = float(model.predict_proba(input_df)[0][1])
    prediction = int(model.predict(input_df)[0])
    risk_level = get_risk_level(probability)
    top_risk_factors = get_top_risk_factors(input_data)

    return {
        "symptom_name": input_data["symptom_name"],
        "symptom_occurred_prediction": prediction,
        "risk_probability": round(probability, 4),
        "risk_percentage": round(probability * 100, 2),
        "risk_level": risk_level,
        "top_risk_factors": top_risk_factors,
        "explanation": generate_explanation(input_data, probability)
    }


def main():
    parser = argparse.ArgumentParser(
        description="Predict symptom risk using trained ML model."
    )

    parser.add_argument(
        "--model",
        type=str,
        default="app/ml/saved_models/symptom_risk_model.joblib",
        help="Path to trained model file."
    )

    parser.add_argument(
        "--symptom-name",
        type=str,
        required=True,
        help="Symptom name, for example Headache, Fatigue, Nausea."
    )

    parser.add_argument("--sleep-hours", type=float, required=True)
    parser.add_argument("--sleep-quality", type=int, required=True)
    parser.add_argument("--stress-level", type=int, required=True)
    parser.add_argument("--water-intake-litres", type=float, required=True)
    parser.add_argument("--screen-time-hours", type=float, required=True)
    parser.add_argument("--caffeine-cups", type=float, required=True)
    parser.add_argument("--exercise-minutes", type=int, required=True)
    parser.add_argument("--work-hours", type=float, required=True)
    parser.add_argument("--travel-minutes", type=int, required=True)

    args = parser.parse_args()

    input_data = {
        "symptom_name": args.symptom_name,
        "sleep_hours": args.sleep_hours,
        "sleep_quality": args.sleep_quality,
        "stress_level": args.stress_level,
        "water_intake_litres": args.water_intake_litres,
        "screen_time_hours": args.screen_time_hours,
        "caffeine_cups": args.caffeine_cups,
        "exercise_minutes": args.exercise_minutes,
        "work_hours": args.work_hours,
        "travel_minutes": args.travel_minutes
    }

    result = predict_symptom_risk(
        input_data=input_data,
        model_path=Path(args.model)
    )

    print(json.dumps(result, indent=4))


if __name__ == "__main__":
    main()
