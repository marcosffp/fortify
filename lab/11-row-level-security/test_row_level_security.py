from app_vulnerable import app as vulnerable_app
from app_secure import app as secure_app


def test_vulnerable_leaks_other_users_note():
    client = vulnerable_app.test_client()

    response = client.get("/notes/2", headers={"X-User-Id": "1"})

    assert response.status_code == 200
    assert response.get_json()["content"] == "Segredo do Bob"


def test_secure_blocks_other_users_note_even_with_same_unscoped_query():
    client = secure_app.test_client()

    response = client.get("/notes/2", headers={"X-User-Id": "1"})

    assert response.status_code == 404


def test_secure_returns_own_note():
    client = secure_app.test_client()

    response = client.get("/notes/1", headers={"X-User-Id": "1"})

    assert response.status_code == 200
    assert response.get_json()["content"] == "Leite, ovos, pão"
