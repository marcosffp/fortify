from app_vulnerable import app as vulnerable_app
from app_secure import app as secure_app

INJECTION_TERM = "x' OR '1'='1' --"


def test_vulnerable_leaks_other_users_notes_via_injection():
    client = vulnerable_app.test_client()

    response = client.get("/notes/search", query_string={"owner_id": 1, "term": INJECTION_TERM})

    titles = [note["title"] for note in response.get_json()["notes"]]
    assert "Senhas do cofre" in titles


def test_secure_blocks_injection():
    client = secure_app.test_client()

    response = client.get("/notes/search", query_string={"owner_id": 1, "term": INJECTION_TERM})

    assert response.get_json()["notes"] == []


def test_vulnerable_benign_search_still_works():
    client = vulnerable_app.test_client()

    response = client.get("/notes/search", query_string={"owner_id": 1, "term": "compras"})

    titles = [note["title"] for note in response.get_json()["notes"]]
    assert titles == ["Lista de compras"]


def test_secure_benign_search_still_works():
    client = secure_app.test_client()

    response = client.get("/notes/search", query_string={"owner_id": 1, "term": "compras"})

    titles = [note["title"] for note in response.get_json()["notes"]]
    assert titles == ["Lista de compras"]
