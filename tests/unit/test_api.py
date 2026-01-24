"""Unit tests for API endpoints"""

import pytest
from fastapi.testclient import TestClient
from src.serving.api import app


@pytest.fixture
def client():
    """Create test client"""
    return TestClient(app)


class TestAPI:
    """Test API endpoints"""
    
    def test_health_check(self, client):
        """Test health check endpoint"""
        response = client.get("/health")
        assert response.status_code == 200
        assert response.json()["status"] == "healthy"
    
    def test_predict_endpoint(self, client):
        """Test prediction endpoint"""
        request_data = {
            "features": {"feature_1": 1.0, "feature_2": 2.0},
            "model_name": "demand_forecaster"
        }
        response = client.post("/predict", json=request_data)
        assert response.status_code == 200
    
    def test_get_models(self, client):
        """Test models listing endpoint"""
        response = client.get("/models")
        assert response.status_code == 200
        assert "models" in response.json()
