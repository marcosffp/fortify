from app_vulnerable import app as vulnerable_app
from app_secure import app as secure_app

MALICIOUS_PAYLOAD = {
    "name": "Eve",
    "email": "eve@example.com",
    "password": "hunter2",
    "role": "admin",
}

BENIGN_PAYLOAD = {
    "name": "Frank",
    "email": "frank@example.com",
    "password": "hunter2",
}


def test_vulnerable_accepts_role_from_payload():
    client = vulnerable_app.test_client()

    response = client.post("/users", json=MALICIOUS_PAYLOAD)

    assert response.status_code == 201
    assert response.get_json()["role"] == "admin"


def test_secure_ignores_role_from_payload():
    client = secure_app.test_client()

    response = client.post("/users", json=MALICIOUS_PAYLOAD)

    assert response.status_code == 201
    assert response.get_json()["role"] == "user"


def test_vulnerable_defaults_to_user_role_for_benign_payload():
    client = vulnerable_app.test_client()

    response = client.post("/users", json=BENIGN_PAYLOAD)

    assert response.status_code == 201
    assert response.get_json()["role"] == "user"
