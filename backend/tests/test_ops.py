import pytest
from fastapi.testclient import TestClient

from sqlalchemy.orm import Session

from app import ops
from app.db import Conversation, Shipment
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
    assert ops.router.routes
    for route in ops.router.routes:  # every console route, including ones added later
        for method in route.methods:
            url = route.path.replace("{cid}", "x")
            assert client.request(method, url, json={}).status_code == 401, url
    assert client.post("/api/ops/login", json={"password": "nope"}).status_code == 401
    assert client.get("/api/ops/me", headers={"Authorization": "Bearer 9999999999.bad"}).status_code == 401
    assert client.get("/api/ops/me", headers=auth(client)).status_code == 200
    monkeypatch.delenv("OPS_PASSWORD")
    assert client.post("/api/ops/login", json={"password": ""}).status_code == 503


def seed(rows):
    with Session(app.state.engine) as s, s.begin():
        for i in range(rows):
            awb = f"AWB{i:05d}"
            s.add(Shipment(tenant=ops.tenant(), awb=awb, ndr_id=f"N{i}", brand="Plum" if i % 2 else "Mamaearth",
                           reason_code="COD_NOT_READY", data={}))
            s.add(Conversation(id=f"c{i}", tenant=ops.tenant(), awb=awb, state="open"))
        s.add(Conversation(id="other", tenant="someone-else", awb="AWB00000", state="open"))


def test_list_filters_and_pages_without_the_tms(client):
    seed(2100)
    get = lambda **p: client.get("/api/ops/conversations", params=p, headers=auth(client)).json()
    first, last = get(), get(page=42)
    assert first["total"] == 2100 and len(first["rows"]) == 50 and len(last["rows"]) == 50
    assert get(brand="Plum")["total"] == 1050 and get(q="awb00007")["total"] == 1
    assert get(state="done")["total"] == 0
    assert app.state.clients == {}  # no TMS client was even created
