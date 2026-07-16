import pytest

from app_vulnerable import app as vulnerable_app
from app_secure import app as secure_app, failed_attempts_by_email

WRONG_PAYLOAD = {"email": "alice@example.com", "password": "wrong-password"}
CORRECT_PAYLOAD = {"email": "alice@example.com", "password": "password123"}


@pytest.fixture(autouse=True)
def reset_secure_state():
    failed_attempts_by_email.clear()
    yield
    failed_attempts_by_email.clear()


def test_vulnerable_allows_unlimited_failed_attempts():
    client = vulnerable_app.test_client()

    for _ in range(10):
        response = client.post("/login", json=WRONG_PAYLOAD)
        assert response.status_code == 401


def test_secure_blocks_after_max_attempts():
    client = secure_app.test_client()

    for _ in range(5):
        response = client.post("/login", json=WRONG_PAYLOAD)
        assert response.status_code == 401

    blocked_response = client.post("/login", json=CORRECT_PAYLOAD)

    assert blocked_response.status_code == 429


def test_secure_allows_login_before_reaching_limit():
    client = secure_app.test_client()

    response = client.post("/login", json=CORRECT_PAYLOAD)

    assert response.status_code == 200
