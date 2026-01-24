"""Load testing using Locust"""

from locust import HttpUser, task, between


class APIUser(HttpUser):
    """Load test user for API"""
    
    wait_time = between(1, 3)
    
    @task(3)
    def health_check(self):
        """Check health endpoint"""
        self.client.get("/health")
    
    @task(2)
    def predict(self):
        """Test prediction endpoint"""
        self.client.post("/predict", json={
            "features": {"feature_1": 1.0, "feature_2": 2.0},
            "model_name": "demand_forecaster"
        })
    
    @task(1)
    def list_models(self):
        """List available models"""
        self.client.get("/models")
