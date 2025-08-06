import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_root_endpoint():
    """Test the root endpoint"""
    response = client.get("/")
    assert response.status_code == 200
    assert "message" in response.json()
    assert "version" in response.json()

def test_health_endpoint():
    """Test the health check endpoint"""
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert "version" in data
    assert "timestamp" in data
    assert "services" in data

def test_upload_documents_unauthorized():
    """Test document upload without authentication"""
    response = client.post("/api/v1/documents/upload")
    assert response.status_code == 401

def test_query_process_unauthorized():
    """Test query processing without authentication"""
    response = client.post("/api/v1/query/process", json={"query": "test"})
    assert response.status_code == 401

def test_invalid_api_key():
    """Test with invalid API key"""
    headers = {"Authorization": "Bearer invalid_key"}
    response = client.get("/api/v1/health", headers=headers)
    assert response.status_code == 401 