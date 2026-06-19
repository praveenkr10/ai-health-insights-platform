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
