import jwt

from app_vulnerable import app as vulnerable_app
from app_secure import app as secure_app
from lab.common.jwt_config import SECRET_KEY, ALGORITHM

LEGIT_TOKEN = jwt.encode({"user_id": 1}, SECRET_KEY, algorithm=ALGORITHM)
FORGED_TOKEN = jwt.encode({"user_id": 1}, "attacker-controlled-secret", algorithm=ALGORITHM)


def test_vulnerable_accepts_token_forged_with_wrong_secret():
    client = vulnerable_app.test_client()

    response = client.get("/profile", headers={"Authorization": f"Bearer {FORGED_TOKEN}"})

    assert response.status_code == 200
    assert response.get_json()["email"] == "alice@example.com"


def test_secure_rejects_token_forged_with_wrong_secret():
    client = secure_app.test_client()

    response = client.get("/profile", headers={"Authorization": f"Bearer {FORGED_TOKEN}"})

    assert response.status_code == 401


def test_secure_accepts_legit_token():
    client = secure_app.test_client()

    response = client.get("/profile", headers={"Authorization": f"Bearer {LEGIT_TOKEN}"})

    assert response.status_code == 200
    assert response.get_json()["email"] == "alice@example.com"


def test_vulnerable_still_accepts_legit_token():
    client = vulnerable_app.test_client()

    response = client.get("/profile", headers={"Authorization": f"Bearer {LEGIT_TOKEN}"})

    assert response.status_code == 200
    assert response.get_json()["email"] == "alice@example.com"
