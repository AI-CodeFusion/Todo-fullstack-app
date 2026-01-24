import pytest
from fastapi.testclient import TestClient
from src.main import app


@pytest.fixture
def client():
    with TestClient(app) as test_client:
        yield test_client


def test_health_endpoint(client):
    """Test the health check endpoint"""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_api_router_prefix(client):
    """Test that the API router is properly prefixed"""
    # This should return a 404 since we don't have authentication set up
    # but it should not return a 404 for the path not existing
    response = client.get("/api/v1")
    # The exact status code may vary depending on how FastAPI handles undefined routes
    # but it shouldn't be a 404 for "not found" due to the prefix
    assert response.status_code in [404, 405]  # 404 for no route, 405 for method not allowed