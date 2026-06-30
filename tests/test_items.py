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


def test_list_items():
    r = client.get("/items/")
    assert r.status_code == 200
    assert isinstance(r.json(), list)


def test_get_missing_item():
    r = client.get("/items/99999")
    assert r.status_code == 404


def test_update_item():
    r = client.post("/items/", json={"name": "original", "description": "first"})
    assert r.status_code == 201
    item_id = r.json()["id"]

    r = client.put(f"/items/{item_id}", json={"name": "updated", "description": "second"})
    assert r.status_code == 200
    data = r.json()
    assert data["id"] == item_id
    assert data["name"] == "updated"
    assert data["description"] == "second"


def test_update_missing_item():
    r = client.put("/items/99999", json={"name": "x", "description": ""})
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
