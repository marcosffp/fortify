from app_vulnerable import app as vulnerable_app
from app_secure import app as secure_app

MALICIOUS_CONTENT = '<img src=x onerror="alert(1)">'
BENIGN_CONTENT = "Comprar pão e leite"


def _create_note(client, content):
    response = client.post("/notes", json={"title": "Nota", "content": content})
    return response.get_json()["id"]


def test_vulnerable_renders_script_payload_unescaped():
    client = vulnerable_app.test_client()
    note_id = _create_note(client, MALICIOUS_CONTENT)

    response = client.get(f"/notes/{note_id}")

    assert response.status_code == 200
    assert MALICIOUS_CONTENT.encode() in response.data


def test_secure_escapes_script_payload():
    client = secure_app.test_client()
    note_id = _create_note(client, MALICIOUS_CONTENT)

    response = client.get(f"/notes/{note_id}")

    assert response.status_code == 200
    assert MALICIOUS_CONTENT.encode() not in response.data
    assert b"&lt;img" in response.data


def test_vulnerable_renders_benign_content_normally():
    client = vulnerable_app.test_client()
    note_id = _create_note(client, BENIGN_CONTENT)

    response = client.get(f"/notes/{note_id}")

    assert response.status_code == 200
    assert BENIGN_CONTENT.encode() in response.data
