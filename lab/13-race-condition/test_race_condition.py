from concurrent.futures import ThreadPoolExecutor

import pytest

from app_vulnerable import app as vulnerable_app, shares_by_note as vulnerable_shares
from app_secure import app as secure_app, shares_by_note as secure_shares, SHARE_LIMIT

CONCURRENT_REQUESTS = 10


@pytest.fixture(autouse=True)
def reset_state():
    vulnerable_shares.clear()
    secure_shares.clear()
    yield
    vulnerable_shares.clear()
    secure_shares.clear()


def _fire_concurrent_shares(client, note_id: int, count: int):
    with ThreadPoolExecutor(max_workers=count) as executor:
        futures = [executor.submit(client.post, f"/notes/{note_id}/share") for _ in range(count)]
        return [future.result() for future in futures]


def test_vulnerable_allows_more_shares_than_the_limit_under_concurrency():
    responses = _fire_concurrent_shares(vulnerable_app.test_client(), 1, CONCURRENT_REQUESTS)

    successful = [r for r in responses if r.status_code == 200]
    assert len(successful) > SHARE_LIMIT


def test_secure_enforces_share_limit_under_concurrency():
    responses = _fire_concurrent_shares(secure_app.test_client(), 1, CONCURRENT_REQUESTS)

    successful = [r for r in responses if r.status_code == 200]
    rejected = [r for r in responses if r.status_code == 409]
    assert len(successful) == SHARE_LIMIT
    assert len(rejected) == CONCURRENT_REQUESTS - SHARE_LIMIT
    assert secure_shares[1] == SHARE_LIMIT


def test_secure_allows_sequential_shares_up_to_the_limit():
    client = secure_app.test_client()

    for _ in range(SHARE_LIMIT):
        response = client.post("/notes/1/share")
        assert response.status_code == 200

    blocked_response = client.post("/notes/1/share")

    assert blocked_response.status_code == 409
