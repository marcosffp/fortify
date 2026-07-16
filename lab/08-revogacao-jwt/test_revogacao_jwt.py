import uuid

import jwt

from app_vulnerable import app as vulnerable_app
from app_secure import app as secure_app
from lab.common.jwt_config import SECRET_KEY, ALGORITHM


def _make_token() -> str:
    return jwt.encode({"user_id": 1, "jti": str(uuid.uuid4())}, SECRET_KEY, algorithm=ALGORITHM)


def test_vulnerable_still_accepts_token_after_logout():
    client = vulnerable_app.test_client()
    token = _make_token()
    headers = {"Authorization": f"Bearer {token}"}

    logout_response = client.post("/logout", headers=headers)
    profile_response = client.get("/profile", headers=headers)

    assert logout_response.status_code == 200
    assert profile_response.status_code == 200


def test_secure_rejects_token_after_logout():
    client = secure_app.test_client()
    token = _make_token()
    headers = {"Authorization": f"Bearer {token}"}

    logout_response = client.post("/logout", headers=headers)
    profile_response = client.get("/profile", headers=headers)

    assert logout_response.status_code == 200
    assert profile_response.status_code == 401


def test_secure_accepts_valid_token_before_logout():
    client = secure_app.test_client()
    token = _make_token()

    response = client.get("/profile", headers={"Authorization": f"Bearer {token}"})

    assert response.status_code == 200
