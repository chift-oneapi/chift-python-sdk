import http.client as httplib
import time

import pytest

from chift.api.client import ChiftClient
from chift.openapi.models import Consumer
from tests.fixtures import client


class _FakeResponse:
    status_code = httplib.OK

    def json(self):
        return {"ok": True}


def _capture_headers(monkeypatch):
    """Patch process_request to capture the headers of the next request."""
    captured = {}

    def fake_process_request(self, request_type, url_path, headers=None, **kw):
        captured.update(headers or {})
        return _FakeResponse()

    monkeypatch.setattr(ChiftClient, "process_request", fake_process_request)
    return captured


def _capture_params(monkeypatch):
    """Patch process_request to capture the params of the next request."""
    captured = {}

    def fake_process_request(self, request_type, url_path, params=None, **kw):
        captured.update(params or {})
        return _FakeResponse()

    monkeypatch.setattr(ChiftClient, "process_request", fake_process_request)
    return captured


def _build_client(chift):
    return ChiftClient(
        client_id=chift.client_id,
        client_secret=chift.client_secret,
        account_id=chift.account_id,
        url_base=chift.url_base,
    )


def test_datalayer_header_sent(chift, monkeypatch):
    captured = _capture_headers(monkeypatch)
    chift_client = _build_client(chift)
    chift_client.datalayer = True

    chift_client.get("/some/path")

    assert captured.get("x-chift-datalayer") == "true"


def test_datalayer_header_if_available(chift, monkeypatch):
    captured = _capture_headers(monkeypatch)
    chift_client = _build_client(chift)
    chift_client.datalayer = "if_available"

    chift_client.get("/some/path")

    assert captured.get("x-chift-datalayer") == "if_available"


def test_datalayer_header_absent_by_default(chift, monkeypatch):
    captured = _capture_headers(monkeypatch)
    chift_client = _build_client(chift)

    chift_client.get("/some/path")

    assert "x-chift-datalayer" not in captured


@pytest.mark.mock_chift_response(client.CONSUMER_ALL, client.CONSUMER_ALL[0])
def test_client_consumer_id(chift):
    chift_client = ChiftClient(
        client_id=chift.client_id,
        client_secret=chift.client_secret,
        account_id=chift.account_id,
        url_base=chift.url_base,
    )

    consumers = chift.Consumer.all(client=chift_client)

    assert consumers

    consumer: Consumer = chift.Consumer.get(
        consumers[0].consumerid, client=chift_client
    )

    assert consumer

    assert consumer.invoicing.Invoice.consumer_id == consumer.consumerid


def test_bool_query_params_normalized_to_lowercase(chift, monkeypatch):
    # Regression: requests.Session stringifies bool params as "True"/"False", while httpx
    # (the test_client engine) lowercases them. The API only accepts lowercase, so make_request
    # must normalize bools itself rather than relying on whichever engine handles the request.
    captured = _capture_params(monkeypatch)
    chift_client = _build_client(chift)

    chift_client.get(
        "/some/path", params={"unposted_allowed": False, "other": True, "kept": "x"}
    )

    assert captured == {"unposted_allowed": "false", "other": "true", "kept": "x"}


def test_consumer_create_classmethod_resolves_create_path(chift, monkeypatch):
    # Regression: Consumer.create() is a classmethod, so CreateMixin.create must resolve the
    # create path without relying on BaseMixin.__init__ having set chift_model_create.
    captured = {}

    def fake_post_one(self, vertical, model, data, extra_path=None, params=None):
        captured["vertical"] = vertical
        captured["model"] = model
        return {"consumerid": "00000000-0000-0000-0000-000000000001", **data}

    monkeypatch.setattr(ChiftClient, "post_one", fake_post_one)
    chift_client = _build_client(chift)

    consumer = chift.Consumer.create({"name": "Acme"}, client=chift_client)

    assert captured["vertical"] == "consumers"
    assert captured["model"] is None
    assert consumer.name == "Acme"


class _TestClient:
    """The in-process engine backbone passes as `test_client`; it has no `post`, so asking `/token` fails."""

    def __init__(self):
        self.authorizations = []

    def request(self, request_type, url, headers=None, **kwargs):
        self.authorizations.append(headers["Authorization"])
        return _FakeResponse()


def _token_provider(*validities):
    tokens = [
        {"access_token": f"token-{index}", "expires_on": time.time() + validity}
        for index, validity in enumerate(validities)
    ]
    return iter(tokens).__next__


def test_token_provider_replaces_the_token_route():
    engine = _TestClient()
    chift_client = ChiftClient(
        test_client=engine, token_provider=_token_provider(1800, 1800)
    )

    chift_client.get("/some/path")
    chift_client.get("/some/path")

    assert engine.authorizations == ["Bearer token-0", "Bearer token-0"]


def test_token_provider_is_called_again_once_the_token_expired():
    engine = _TestClient()
    chift_client = ChiftClient(
        test_client=engine, token_provider=_token_provider(-1, 1800)
    )

    chift_client.get("/some/path")
    chift_client.get("/some/path")

    assert engine.authorizations == ["Bearer token-0", "Bearer token-1"]


def test_token_provider_authenticates_the_http_session():
    chift_client = ChiftClient(token_provider=_token_provider(1800))

    assert chift_client.session.auth.get_auth_header() == {
        "Authorization": "Bearer token-0"
    }
