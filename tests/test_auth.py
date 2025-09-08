import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_signup():
    response = client.post("/api/v1/signup", json={
        "name": "Test User",
        "email": "test@example.com",
        "password": "testpassword"
    })
    assert response.status_code == 200
    assert response.json()["email"] == "test@example.com"

def test_login():
    # First signup
    client.post("/api/v1/signup", json={
        "name": "Login Test",
        "email": "login@example.com",
        "password": "testpassword"
    })
    
    # Then login
    response = client.post("/api/v1/login", json={
        "email": "login@example.com",
        "password": "testpassword"
    })
    assert response.status_code == 200
    assert "access_token" in response.json()

# tests/test_main.py
def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}

def test_overbooking_prevention():
    # Create class with 1 slot, try booking twice
    pass
