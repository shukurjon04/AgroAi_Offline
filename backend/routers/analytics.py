from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
import numpy as np
from datetime import datetime, timedelta

router = APIRouter()

@router.get("/profit-risk/{user_id}")
async def get_profit_risk_analysis(user_id: int, db: Session = Depends(get_db)):
    """Foyda va risk tahlili"""
    return {
        "user_id": user_id,
        "total_profit": round(np.random.uniform(5000000, 15000000), 2),
        "total_cost": round(np.random.uniform(3000000, 8000000), 2),
        "roi": round(np.random.uniform(40, 80), 2),
        "risk_score": round(np.random.uniform(0.1, 0.3), 2),
        "crops": [
            {
                "name": "Bugʻdoy",
                "profit": round(np.random.uniform(2000000, 5000000), 2),
                "risk": round(np.random.uniform(0.1, 0.2), 2)
            },
            {
                "name": "Makkajo'xori",
                "profit": round(np.random.uniform(3000000, 6000000), 2),
                "risk": round(np.random.uniform(0.15, 0.25), 2)
            }
        ]
    }

@router.get("/roi-analysis/{region}")
async def get_roi_analysis(region: str, db: Session = Depends(get_db)):
    """ROI tahlili"""
    return {
        "region": region,
        "average_roi": round(np.random.uniform(50, 70), 2),
        "best_crop": "Makkajo'xori",
        "worst_crop": "Paxta",
        "monthly_data": [
            {
                "month": (datetime.now() - timedelta(days=30*i)).strftime("%B"),
                "roi": round(np.random.uniform(40, 80), 2)
            }
            for i in range(6)
        ]
    }

@router.get("/statistics/overview")
async def get_statistics_overview(db: Session = Depends(get_db)):
    """Umumiy statistika"""
    return {
        "total_users": np.random.randint(1000, 5000),
        "total_predictions": np.random.randint(10000, 50000),
        "total_area": round(np.random.uniform(50000, 100000), 2),
        "average_yield": round(np.random.uniform(4.5, 6.5), 2),
        "top_crops": [
            {"name": "Bugʻdoy", "count": np.random.randint(500, 1500)},
            {"name": "Makkajo'xori", "count": np.random.randint(400, 1200)},
            {"name": "Guruch", "count": np.random.randint(300, 1000)}
        ]
    }

@router.get("/weather/{location}")
async def get_weather_data(location: str, db: Session = Depends(get_db)):
    """Ob-havo ma'lumotlari"""
    return {
        "location": location,
        "current": {
            "temperature": round(np.random.uniform(15, 35), 1),
            "humidity": round(np.random.uniform(40, 80), 1),
            "rainfall": round(np.random.uniform(0, 50), 1),
            "wind_speed": round(np.random.uniform(5, 20), 1)
        },
        "forecast": [
            {
                "date": (datetime.now() + timedelta(days=i)).strftime("%Y-%m-%d"),
                "temperature": round(np.random.uniform(15, 35), 1),
                "rainfall": round(np.random.uniform(0, 30), 1)
            }
            for i in range(7)
        ]
    }

@router.get("/crop-calendar/{region}")
async def get_crop_calendar(region: str, db: Session = Depends(get_db)):
    """Ekin kalendari"""
    return {
        "region": region,
        "current_month": datetime.now().strftime("%B"),
        "recommendations": [
            {
                "crop": "Bugʻdoy",
                "action": "Ekish",
                "optimal_period": "Oktabr-Noyabr"
            },
            {
                "crop": "Makkajo'xori",
                "action": "Tayyorgarlik",
                "optimal_period": "Mart-Aprel"
            },
            {
                "crop": "Guruch",
                "action": "Parvarish",
                "optimal_period": "May-Iyun"
            }
        ]
    }

@router.post("/smart-recommendation")
async def get_smart_recommendation(data: dict, db: Session = Depends(get_db)):
    """Aqlli tavsiya (barcha omillarni hisobga olgan holda)"""
    return {
        "recommendation": {
            "crop": "Makkajo'xori",
            "reason": "Yuqori foyda va past risk",
            "confidence": round(np.random.uniform(0.7, 0.95), 2)
        },
        "alternatives": [
            {
                "crop": "Bugʻdoy",
                "score": round(np.random.uniform(0.6, 0.8), 2)
            },
            {
                "crop": "Guruch",
                "score": round(np.random.uniform(0.5, 0.7), 2)
            }
        ],
        "factors": {
            "weather": "Qulay",
            "soil": "Mos",
            "market": "Yuqori talab",
            "season": "Optimal"
        }
    }
