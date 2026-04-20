from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional

class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str

class UserResponse(BaseModel):
    id: int
    username: str
    email: str
    role: str
    created_at: datetime
    
    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type: str

class CropCreate(BaseModel):
    name: str
    scientific_name: Optional[str] = None
    type: str
    category: Optional[str] = None
    season: str
    avg_yield: float
    risk_factor: float
    water_requirement: Optional[str] = None
    soil_ph_min: Optional[float] = None
    soil_ph_max: Optional[float] = None
    temp_min: Optional[float] = None
    temp_max: Optional[float] = None
    growth_duration: Optional[int] = None
    market_price: Optional[float] = None
    description: Optional[str] = None

class DiseaseDetectionRequest(BaseModel):
    image_base64: str
    crop_type: Optional[str] = None

class DiseaseDetectionResponse(BaseModel):
    disease_name: str
    confidence: float
    severity: str
    treatment: str

class ForecastRequest(BaseModel):
    crop_id: int
    land_area: float
    soil_type: str
    location: str

class ForecastResponse(BaseModel):
    predicted_yield: float
    cost: float
    profit: float
    risk: float
    harvest_time: str

class DecisionRequest(BaseModel):
    land_area: float
    soil_type: str
    location: str
    budget: float
    goal: str

class DecisionResponse(BaseModel):
    recommended_crop: str
    expected_yield: float
    cost: float
    profit: float
    risk: float
    harvest_months: int
