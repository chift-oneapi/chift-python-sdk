import uuid

import pytest

from chift.api.client import ChiftClient
from chift.openapi.models import AccessLink, Consumer

ACCESS_LINK = {
    "id": str(uuid.uuid4()),
    "url": "https://chift.app/link/abc",
    "expires_at": "2026-12-13T10:00:00Z",
}


@pytest.fixture
def calls(monkeypatch):
    recorded = []
    responses = iter([ACCESS_LINK, True, True])

    def fake_make_request(self, method, path, data=None, params=None, **kw):
        recorded.append((method, path, data))
        return next(responses)

    monkeypatch.setattr(ChiftClient, "make_request", fake_make_request)
    return recorded


def test_access_links_and_reminders(test_consumer: Consumer, calls):
    consumer_id = test_consumer.consumerid
    syncid = str(uuid.uuid4())

    link = test_consumer.AccessLink.create({"syncid": syncid})
    assert isinstance(link, AccessLink)
    assert link.url == ACCESS_LINK["url"]

    assert test_consumer.AccessLink.delete(str(link.id)) is True
    assert test_consumer.EmailReminder.create() is True

    assert calls == [
        ("POST", f"/consumers/{consumer_id}/access-links", {"syncid": syncid}),
        ("DELETE", f"/consumers/{consumer_id}/access-links/{link.id}", None),
        ("POST", f"/consumers/{consumer_id}/reminders", {}),
    ]
