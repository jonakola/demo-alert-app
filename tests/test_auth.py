import time
from fastapi.testclient import TestClient
from app.main import app
from app.auth import create_token

client = TestClient(app)

def test_health():
    resp = client.get("/health")
    assert resp.status_code == 200

def test_profile_with_valid_token():
    token = create_token("user-1", "alice@example.com", "user", expires_in=3600)
    resp = client.get("/api/profile", headers={"Authorization": f"Bearer {token}"})
    assert resp.status_code == 200
    assert resp.json()["email"] == "alice@example.com"

def test_expired_token_rejected():
    token = create_token("user-2", "bob@example.com", "user", expires_in=-3600)
    resp = client.get("/api/profile", headers={"Authorization": f"Bearer {token}"})
    assert resp.status_code == 401

def test_admin_access():
    token = create_token("admin-1", "admin@example.com", "admin", expires_in=3600)
    resp = client.get("/api/admin", headers={"Authorization": f"Bearer {token}"})
    assert resp.status_code == 200

def test_non_admin_rejected():
    token = create_token("user-3", "carol@example.com", "user", expires_in=3600)
    resp = client.get("/api/admin", headers={"Authorization": f"Bearer {token}"})
    assert resp.status_code == 403
