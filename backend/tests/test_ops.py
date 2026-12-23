import pytest
from fastapi.testclient import TestClient

from app.main import app


@pytest.fixture
def client(tmp_path, monkeypatch):
    monkeypatch.setenv("DATABASE_URL", f"sqlite:///{tmp_path}/ops.db")
    monkeypatch.setenv("OPS_PASSWORD", "test-pass")
    monkeypatch.setenv("TMS_API_KEY", "test-key")
    monkeypatch.setenv("POLL_SECONDS", "0")
    with TestClient(app) as c:
        yield c


def auth(client):
    token = client.post("/api/ops/login", json={"password": "test-pass"}).json()["token"]
    return {"Authorization": f"Bearer {token}"}


def test_console_needs_login(client, monkeypatch):
    for route in app.routes:
        path = getattr(route, "path", "")
        if path.startswith("/api/ops") and path != "/api/ops/login":
            for method in route.methods:
                url = path.replace("{cid}", "x")
                assert client.request(method, url, json={}).status_code == 401, url
    assert client.post("/api/ops/login", json={"password": "nope"}).status_code == 401
    assert client.get("/api/ops/me", headers={"Authorization": "Bearer 9999999999.bad"}).status_code == 401
    assert client.get("/api/ops/me", headers=auth(client)).status_code == 200
    monkeypatch.delenv("OPS_PASSWORD")
    assert client.post("/api/ops/login", json={"password": ""}).status_code == 503
