from app_vulnerable import app as vulnerable_app
from app_secure import app as secure_app

OWNER_HEADERS = {"X-User-Id": "1"}


def _create_note(client):
    response = client.post(
        "/notes",
        json={"title": "Nota", "content": "Assunto"},
        headers=OWNER_HEADERS,
    )
    return response.get_json()["id"]


def test_vulnerable_reassigns_owner_via_body():
    client = vulnerable_app.test_client()
    note_id = _create_note(client)

    response = client.patch(f"/notes/{note_id}", json={"owner_id": 2}, headers=OWNER_HEADERS)

    assert response.status_code == 200
    assert response.get_json()["owner_id"] == 2


def test_secure_ignores_owner_id_in_body():
    client = secure_app.test_client()
    note_id = _create_note(client)

    response = client.patch(f"/notes/{note_id}", json={"owner_id": 2}, headers=OWNER_HEADERS)

    assert response.status_code == 200
    assert response.get_json()["owner_id"] == 1


def test_secure_updates_title_normally_for_benign_payload():
    client = secure_app.test_client()
    note_id = _create_note(client)

    response = client.patch(f"/notes/{note_id}", json={"title": "Nova nota"}, headers=OWNER_HEADERS)

    assert response.status_code == 200
    assert response.get_json()["title"] == "Nova nota"
    assert response.get_json()["owner_id"] == 1
