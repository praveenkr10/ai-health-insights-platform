import uuid

from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def create_test_user():
    unique_email = f"test_{uuid.uuid4().hex[:8]}@example.com"

    user_payload = {
        "name": "Test User",
        "email": unique_email,
        "password": "test1234"
    }

    register_response = client.post(
        "/users/register",
        json=user_payload
    )

    assert register_response.status_code == 200

    login_response = client.post(
        "/users/login",
        json={
            "email": unique_email,
            "password": "test1234"
        }
    )

    assert login_response.status_code == 200

    token = login_response.json()["access_token"]

    return unique_email, token


def test_health_check():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "OK"}


def test_user_registration_and_login():
    unique_email, token = create_test_user()

    assert unique_email is not None
    assert token is not None
    assert len(token) > 20


def test_get_current_user_profile():
    unique_email, token = create_test_user()

    response = client.get(
        "/users/me",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["email"] == unique_email
    assert "password" not in data
    assert "password_hash" not in data


def test_create_and_list_symptom_log():
    _, token = create_test_user()

    symptom_payload = {
        "symptom_name": "Headache",
        "severity": 7,
        "notes": "Test symptom from automated test"
    }

    create_response = client.post(
        "/symptoms/",
        json=symptom_payload,
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert create_response.status_code == 200

    created_symptom = create_response.json()

    assert created_symptom["symptom_name"] == "Headache"
    assert created_symptom["severity"] == 7

    list_response = client.get(
        "/symptoms/",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert list_response.status_code == 200

    symptoms = list_response.json()

    assert isinstance(symptoms, list)
    assert len(symptoms) >= 1


def test_ml_predict_symptom_risk_endpoint():
    _, token = create_test_user()

    prediction_payload = {
        "symptom_name": "Headache",
        "sleep_hours": 5,
        "sleep_quality": 2,
        "stress_level": 8,
        "water_intake_litres": 1.2,
        "screen_time_hours": 9,
        "caffeine_cups": 3,
        "exercise_minutes": 0,
        "work_hours": 8,
        "travel_minutes": 60
    }

    response = client.post(
        "/ml/predict-symptom-risk",
        json=prediction_payload,
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code in [200, 500]

    data = response.json()

    if response.status_code == 200:
        assert data["symptom_name"] == "Headache"
        assert "symptom_occurred_prediction" in data
        assert "risk_probability" in data
        assert "risk_percentage" in data
        assert "risk_level" in data
        assert "top_risk_factors" in data
        assert "explanation" in data
        assert isinstance(data["top_risk_factors"], list)

    if response.status_code == 500:
        assert "detail" in data
        assert "model" in data["detail"].lower()


def test_ml_feature_importance_endpoint():
    _, token = create_test_user()

    response = client.get(
        "/ml/feature-importance",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code in [200, 500]

    data = response.json()

    if response.status_code == 200:
        assert "model_name" in data
        assert "top_features" in data
        assert isinstance(data["top_features"], list)

        if len(data["top_features"]) > 0:
            assert "feature" in data["top_features"][0]
            assert "importance" in data["top_features"][0]

    if response.status_code == 500:
        assert "detail" in data
        assert "model" in data["detail"].lower()


def test_ml_model_metrics_endpoint():
    _, token = create_test_user()

    response = client.get(
        "/ml/model-metrics",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code in [200, 500]

    data = response.json()

    if response.status_code == 200:
        assert data["model_type"] == "RandomForestClassifier"
        assert data["dataset_type"] == "Synthetic health data"
        assert "accuracy" in data
        assert "precision" in data
        assert "recall" in data
        assert "f1_score" in data
        assert "roc_auc" in data
        assert "note" in data

    if response.status_code == 500:
        assert "detail" in data
        assert "metrics" in data["detail"].lower()
