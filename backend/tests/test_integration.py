"""
Integration Tests for AgroAI Pro
Tests complete workflows across multiple endpoints
"""
import pytest
from fastapi.testclient import TestClient
from main import app
import os

client = TestClient(app)

class TestUserWorkflow:
    """Test complete user workflow"""
    
    def test_user_registration_and_login(self):
        """Test user can register and login"""
        # Register
        register_response = client.post("/api/auth/register", json={
            "username": "integration_test_user",
            "email": "integration@test.com",
            "password": "testpass123"
        })
        assert register_response.status_code == 200
        user_data = register_response.json()
        assert "id" in user_data
        
        # Login
        login_response = client.post("/api/auth/login", data={
            "username": "integration_test_user",
            "password": "testpass123"
        })
        assert login_response.status_code == 200
        token_data = login_response.json()
        assert "access_token" in token_data
        return token_data["access_token"]

class TestCropWorkflow:
    """Test crop-related workflows"""
    
    def test_crop_recommendation_workflow(self):
        """Test complete crop recommendation workflow"""
        # Get all crops
        crops_response = client.get("/api/crops")
        assert crops_response.status_code == 200
        crops = crops_response.json()
        assert isinstance(crops, list)
        
        # Get recommendation
        recommendation_response = client.post("/api/decision/recommend", json={
            "land_area": 10.0,
            "soil_type": "loam",
            "location": "Fergana",
            "budget": 5000.0,
            "goal": "max_profit"
        })
        assert recommendation_response.status_code == 200
        recommendation = recommendation_response.json()
        assert "recommended_crop" in recommendation
        assert "expected_yield" in recommendation

class TestForecastWorkflow:
    """Test yield forecast workflows"""
    
    def test_yield_forecast_workflow(self):
        """Test complete yield forecast workflow"""
        # Make prediction
        forecast_response = client.post("/api/forecast/predict", json={
            "crop_id": 1,
            "land_area": 10.0,
            "soil_type": "loam",
            "location": "Tashkent"
        })
        assert forecast_response.status_code == 200
        forecast = forecast_response.json()
        assert "predicted_yield" in forecast
        assert "profit" in forecast
        assert "cost" in forecast
        
        # Check history (should work even if empty)
        history_response = client.get("/api/forecast/history/1")
        assert history_response.status_code == 200
        history = history_response.json()
        assert "forecasts" in history

class TestAnalyticsWorkflow:
    """Test analytics workflows"""
    
    def test_analytics_workflow(self):
        """Test analytics endpoints"""
        # Get statistics
        stats_response = client.get("/api/analytics/statistics/overview")
        assert stats_response.status_code == 200
        stats = stats_response.json()
        assert "total_users" in stats
        
        # Get profit/risk analysis
        profit_risk_response = client.get("/api/analytics/profit-risk/1")
        assert profit_risk_response.status_code == 200
        profit_risk = profit_risk_response.json()
        assert "crops" in profit_risk

class TestErrorHandling:
    """Test error handling"""
    
    def test_invalid_forecast_data(self):
        """Test forecast with invalid data"""
        response = client.post("/api/forecast/predict", json={
            "crop_id": "invalid",  # Should be int
            "land_area": 10.0,
            "soil_type": "loam",
            "location": "Tashkent"
        })
        assert response.status_code == 422  # Validation error
    
    def test_invalid_recommendation_data(self):
        """Test recommendation with invalid data"""
        response = client.post("/api/decision/recommend", json={
            "land_area": -10.0,  # Negative area
            "soil_type": "loam",
            "location": "Fergana",
            "budget": 5000.0,
            "goal": "max_profit"
        })
        # Should handle gracefully
        assert response.status_code in [200, 400, 422]
    
    def test_nonexistent_endpoint(self):
        """Test accessing non-existent endpoint"""
        response = client.get("/api/nonexistent")
        assert response.status_code == 404

class TestHealthChecks:
    """Test health check endpoints"""
    
    def test_root_endpoint(self):
        """Test root endpoint"""
        response = client.get("/")
        assert response.status_code == 200
        data = response.json()
        assert "message" in data
    
    def test_health_endpoint(self):
        """Test health check endpoint"""
        response = client.get("/health")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"
        assert "services" in data

if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])
