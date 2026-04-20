"""
API Tests for AgroAI Pro
"""
import pytest
from fastapi.testclient import TestClient
from main import app
from database import Base, engine
import os

# Test database
os.environ["DATABASE_URL"] = "sqlite:///./test.db"

client = TestClient(app)

@pytest.fixture(scope="module")
def setup_database():
    """Setup test database"""
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)

def test_root():
    """Test root endpoint"""
    response = client.get("/")
    assert response.status_code == 200
    assert "message" in response.json()

def test_register_user():
    """Test user registration"""
    response = client.post("/api/auth/register", json={
        "username": "testuser",
        "email": "test@example.com",
        "password": "testpass123"
    })
    assert response.status_code == 200
    assert "id" in response.json()

def test_login_user():
    """Test user login"""
    # First register
    client.post("/api/auth/register", json={
        "username": "logintest",
        "email": "login@example.com",
        "password": "testpass123"
    })
    
    # Then login
    response = client.post("/api/auth/login", data={
        "username": "logintest",
        "password": "testpass123"
    })
    assert response.status_code == 200
    assert "access_token" in response.json()

def test_get_crops():
    """Test get all crops"""
    response = client.get("/api/crops")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_create_crop():
    """Test create crop"""
    response = client.post("/api/crops", json={
        "name": "Test Crop",
        "type": "grain",
        "season": "summer",
        "avg_yield": 3.5,
        "risk_factor": 0.1
    })
    assert response.status_code == 200
    assert response.json()["name"] == "Test Crop"

def test_disease_detection_no_file():
    """Test disease detection without file"""
    response = client.post("/api/disease/detect")
    assert response.status_code == 422  # Validation error

def test_forecast_prediction():
    """Test yield forecast"""
    response = client.post("/api/forecast/predict", json={
        "crop_id": 1,
        "land_area": 10.0,
        "soil_type": "loam",
        "location": "Tashkent"
    })
    assert response.status_code == 200
    assert "predicted_yield" in response.json()
    assert "profit" in response.json()

def test_crop_recommendation():
    """Test crop recommendation"""
    response = client.post("/api/decision/recommend", json={
        "land_area": 10.0,
        "soil_type": "loam",
        "location": "Fergana",
        "budget": 5000.0,
        "goal": "max_profit"
    })
    assert response.status_code == 200
    assert "recommended_crop" in response.json()
    assert "expected_yield" in response.json()

def test_invalid_forecast_data():
    """Test forecast with invalid data"""
    response = client.post("/api/forecast/predict", json={
        "crop_id": "invalid",  # Should be int
        "land_area": 10.0,
        "soil_type": "loam",
        "location": "Tashkent"
    })
    assert response.status_code == 422

def test_recommendation_insufficient_budget():
    """Test recommendation with low budget"""
    response = client.post("/api/decision/recommend", json={
        "land_area": 100.0,
        "soil_type": "loam",
        "location": "Fergana",
        "budget": 100.0,  # Very low budget
        "goal": "max_profit"
    })
    assert response.status_code == 200
    # Should still return response, possibly with warning

if __name__ == "__main__":
    pytest.main([__file__, "-v"])
