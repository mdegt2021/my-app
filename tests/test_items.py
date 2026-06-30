from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}


def test_create_and_get_item():
    r = client.post("/items/", json={"name": "widget", "description": "a widget"})
    assert r.status_code == 201
    data = r.json()
    assert data["name"] == "widget"
    item_id = data["id"]

    r = client.get(f"/items/{item_id}")
    assert r.status_code == 200
    assert r.json()["id"] == item_id


def test_get_missing_item():
    r = client.get("/items/99999")
    assert r.status_code == 404


def test_delete_item():
    r = client.post("/items/", json={"name": "to-delete", "description": "temp"})
    assert r.status_code == 201
    item_id = r.json()["id"]

    r = client.delete(f"/items/{item_id}")
    assert r.status_code == 204

    r = client.get(f"/items/{item_id}")
    assert r.status_code == 404


def test_delete_missing_item():
    r = client.delete("/items/99999")
    assert r.status_code == 404
