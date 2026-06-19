import argparse
import csv
import math
import random
from datetime import date, timedelta
from pathlib import Path


SYMPTOMS = [
    "Headache",
    "Fatigue",
    "Nausea",
    "Stomach pain",
    "Anxiety"
]


def sigmoid(value: float) -> float:
    return 1 / (1 + math.exp(-value))


def generate_user_day(day_index: int):
    log_date = date.today() - timedelta(days=day_index)

    sleep_hours = round(random.uniform(3.5, 9.5), 1)
    sleep_quality = random.randint(1, 5)
    stress_level = random.randint(1, 10)
    water_intake_litres = round(random.uniform(0.5, 4.0), 1)
    screen_time_hours = round(random.uniform(1.0, 12.0), 1)
    caffeine_cups = random.randint(0, 5)
    exercise_minutes = random.choice([0, 0, 15, 30, 45, 60, 90])
    work_hours = round(random.uniform(0, 10), 1)
    travel_minutes = random.choice([0, 10, 20, 30, 45, 60, 90, 120])

    return {
        "log_date": log_date.isoformat(),
        "sleep_hours": sleep_hours,
        "sleep_quality": sleep_quality,
        "stress_level": stress_level,
        "water_intake_litres": water_intake_litres,
        "screen_time_hours": screen_time_hours,
        "caffeine_cups": caffeine_cups,
        "exercise_minutes": exercise_minutes,
        "work_hours": work_hours,
        "travel_minutes": travel_minutes
    }


def symptom_probability(symptom_name: str, row: dict) -> float:
    sleep_hours = row["sleep_hours"]
    sleep_quality = row["sleep_quality"]
    stress_level = row["stress_level"]
    water = row["water_intake_litres"]
    screen_time = row["screen_time_hours"]
    caffeine = row["caffeine_cups"]
    exercise = row["exercise_minutes"]
    work_hours = row["work_hours"]
    travel = row["travel_minutes"]

    score = -2.0

    if symptom_name == "Headache":
        score += 0.45 * max(0, 6 - sleep_hours)
        score += 0.25 * stress_level
        score += 0.22 * max(0, screen_time - 6)
        score += 0.35 * max(0, 1.8 - water)
        score += 0.20 * caffeine

    elif symptom_name == "Fatigue":
        score += 0.55 * max(0, 7 - sleep_hours)
        score += 0.30 * max(0, 3 - sleep_quality)
        score += 0.18 * work_hours
        score += 0.25 * max(0, 30 - exercise) / 30
        score += 0.12 * travel / 30

    elif symptom_name == "Nausea":
        score += 0.20 * stress_level
        score += 0.25 * caffeine
        score += 0.25 * max(0, 1.5 - water)
        score += 0.15 * max(0, screen_time - 7)

    elif symptom_name == "Stomach pain":
        score += 0.18 * stress_level
        score += 0.20 * caffeine
        score += 0.25 * max(0, 1.5 - water)
        score += random.uniform(0, 1.2)

    elif symptom_name == "Anxiety":
        score += 0.42 * stress_level
        score += 0.20 * max(0, screen_time - 6)
        score += 0.20 * max(0, 6 - sleep_hours)
        score += 0.10 * work_hours

    probability = sigmoid(score - 2.5)

    return round(min(max(probability, 0.02), 0.95), 3)


def generate_dataset(rows: int, output_path: Path):
    random.seed(42)

    fieldnames = [
        "log_date",
        "symptom_name",
        "sleep_hours",
        "sleep_quality",
        "stress_level",
        "water_intake_litres",
        "screen_time_hours",
        "caffeine_cups",
        "exercise_minutes",
        "work_hours",
        "travel_minutes",
        "symptom_probability",
        "symptom_occurred",
        "severity"
    ]

    output_path.parent.mkdir(parents=True, exist_ok=True)

    with output_path.open("w", newline="") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()

        for index in range(rows):
            base_row = generate_user_day(index)

            symptom_name = random.choice(SYMPTOMS)
            probability = symptom_probability(symptom_name, base_row)
            symptom_occurred = 1 if random.random() < probability else 0

            if symptom_occurred:
                severity = min(
                    10,
                    max(
                        1,
                        round(probability * 10 + random.uniform(-1.5, 1.5))
                    )
                )
            else:
                severity = 0

            row = {
                **base_row,
                "symptom_name": symptom_name,
                "symptom_probability": probability,
                "symptom_occurred": symptom_occurred,
                "severity": severity
            }

            writer.writerow(row)


def main():
    parser = argparse.ArgumentParser(
        description="Generate synthetic health data for ML model training."
    )

    parser.add_argument(
        "--rows",
        type=int,
        default=5000,
        help="Number of synthetic records to generate."
    )

    parser.add_argument(
        "--output",
        type=str,
        default="app/ml/data/synthetic_health_data.csv",
        help="Output CSV file path."
    )

    args = parser.parse_args()

    output_path = Path(args.output)
    generate_dataset(args.rows, output_path)

    print(f"Synthetic dataset created successfully: {output_path}")
    print(f"Rows generated: {args.rows}")


if __name__ == "__main__":
    main()
