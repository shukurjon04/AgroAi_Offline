from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship
from datetime import datetime
from database import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    email = Column(String, unique=True, index=True)
    password = Column(String)
    role = Column(String, default="farmer")
    created_at = Column(DateTime, default=datetime.utcnow)
    lands = relationship("Land", back_populates="owner")

class Crop(Base):
    __tablename__ = "crops"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    scientific_name = Column(String)
    type = Column(String, index=True)  # vegetable, fruit, grain, legume, etc.
    category = Column(String, index=True)  # food, feed, fiber, oil, etc.
    season = Column(String)
    avg_yield = Column(Float)
    risk_factor = Column(Float)
    water_requirement = Column(String)  # low, medium, high
    soil_ph_min = Column(Float)
    soil_ph_max = Column(Float)
    temp_min = Column(Float)
    temp_max = Column(Float)
    growth_duration = Column(Integer)  # days
    market_price = Column(Float)  # USD per kg
    description = Column(Text)

class Land(Base):
    __tablename__ = "lands"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    area = Column(Float)
    soil_type = Column(String)
    location = Column(String)
    owner = relationship("User", back_populates="lands")

class Disease(Base):
    __tablename__ = "diseases"
    id = Column(Integer, primary_key=True, index=True)
    crop_id = Column(Integer, ForeignKey("crops.id"))
    name = Column(String)
    severity = Column(String)
    treatment = Column(Text)

class Weather(Base):
    __tablename__ = "weather"
    id = Column(Integer, primary_key=True, index=True)
    location = Column(String)
    date = Column(DateTime, default=datetime.utcnow)
    temperature = Column(Float)
    humidity = Column(Float)
    rainfall = Column(Float)

class YieldForecast(Base):
    __tablename__ = "yield_forecasts"
    id = Column(Integer, primary_key=True, index=True)
    crop_id = Column(Integer, ForeignKey("crops.id"))
    user_id = Column(Integer, ForeignKey("users.id"))
    predicted_yield = Column(Float)
    cost = Column(Float)
    profit = Column(Float)
    risk = Column(Float)
    created_at = Column(DateTime, default=datetime.utcnow)
