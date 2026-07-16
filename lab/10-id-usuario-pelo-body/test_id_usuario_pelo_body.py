from app_vulnerable import app as vulnerable_app
from app_secure import app as secure_app

MALICIOUS_PAYLOAD = {"title": "Nota", "content": "Assunto", "owner_id": 2}
BENIGN_PAYLOAD = {"title": "Nota", "content": "Assunto"}


def test_vulnerable_creates_note_owned_by_id_from_body():
    client = vulnerable_app.test_client()

    response = client.post("/notes", json=MALICIOUS_PAYLOAD, headers={"X-User-Id": "1"})

    assert response.status_code == 201
    assert response.get_json()["owner_id"] == 2


def test_secure_ignores_owner_id_from_body():
    client = secure_app.test_client()

    response = client.post("/notes", json=MALICIOUS_PAYLOAD, headers={"X-User-Id": "1"})

    assert response.status_code == 201
    assert response.get_json()["owner_id"] == 1


def test_vulnerable_defaults_to_authenticated_user_for_benign_payload():
    client = vulnerable_app.test_client()

    response = client.post("/notes", json=BENIGN_PAYLOAD, headers={"X-User-Id": "1"})

    assert response.status_code == 201
    assert response.get_json()["owner_id"] == 1
