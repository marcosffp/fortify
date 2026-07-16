from app_vulnerable import app as vulnerable_app
from app_secure import app as secure_app

UNKNOWN_EMAIL_PAYLOAD = {"email": "ghost@example.com", "password": "whatever"}
WRONG_PASSWORD_PAYLOAD = {"email": "alice@example.com", "password": "wrong-password"}
CORRECT_PAYLOAD = {"email": "alice@example.com", "password": "password123"}


def test_vulnerable_returns_404_for_unknown_email():
    client = vulnerable_app.test_client()

    response = client.post("/login", json=UNKNOWN_EMAIL_PAYLOAD)

    assert response.status_code == 404


def test_vulnerable_returns_401_for_wrong_password_on_known_email():
    client = vulnerable_app.test_client()

    response = client.post("/login", json=WRONG_PASSWORD_PAYLOAD)

    assert response.status_code == 401


def test_secure_returns_same_response_for_unknown_email_and_wrong_password():
    client = secure_app.test_client()

    unknown_email_response = client.post("/login", json=UNKNOWN_EMAIL_PAYLOAD)
    wrong_password_response = client.post("/login", json=WRONG_PASSWORD_PAYLOAD)

    assert unknown_email_response.status_code == wrong_password_response.status_code == 401
    assert unknown_email_response.get_json() == wrong_password_response.get_json()


def test_secure_accepts_correct_credentials():
    client = secure_app.test_client()

    response = client.post("/login", json=CORRECT_PAYLOAD)

    assert response.status_code == 200
