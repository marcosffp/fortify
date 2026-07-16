from app_vulnerable import app as vulnerable_app
from app_secure import app as secure_app


def test_vulnerable_leaks_owner_password_hash():
    client = vulnerable_app.test_client()

    response = client.get("/notes/1")

    assert response.status_code == 200
    owner = response.get_json()["owner"]
    assert owner["email"] == "alice@example.com"
    assert "password_hash" in owner


def test_secure_exposes_only_owner_name():
    client = secure_app.test_client()

    response = client.get("/notes/1")

    assert response.status_code == 200
    assert response.get_json()["owner"] == {"name": "Alice"}


def test_secure_still_returns_note_content():
    client = secure_app.test_client()

    response = client.get("/notes/1")

    assert response.status_code == 200
    assert response.get_json()["content"] == "Leite, ovos, pão"
