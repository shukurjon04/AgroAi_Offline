from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from sqlalchemy import or_
from database import get_db
from models import Crop
from schemas import CropCreate
from typing import List, Optional

router = APIRouter()

@router.post("/")
def create_crop(crop: CropCreate, db: Session = Depends(get_db)):
    new_crop = Crop(**crop.dict())
    db.add(new_crop)
    db.commit()
    db.refresh(new_crop)
    return new_crop

@router.get("/")
def get_crops(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    search: Optional[str] = None,
    crop_type: Optional[str] = None,
    category: Optional[str] = None,
    season: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """
    Ekinlarni olish (pagination va filter bilan)
    
    Parameters:
    - skip: Nechta yozuvni o'tkazib yuborish (default: 0)
    - limit: Maksimal yozuvlar soni (default: 100, max: 1000)
    - search: Ekin nomi bo'yicha qidirish
    - crop_type: Ekin turi (grain, vegetable, fruit, etc.)
    - category: Kategoriya (food, feed, fiber, oil, etc.)
    - season: Mavsum (spring, summer, autumn, winter, all_year)
    """
    query = db.query(Crop)
    
    # Search filter
    if search:
        query = query.filter(
            or_(
                Crop.name.ilike(f"%{search}%"),
                Crop.scientific_name.ilike(f"%{search}%")
            )
        )
    
    # Type filter
    if crop_type:
        query = query.filter(Crop.type == crop_type)
    
    # Category filter
    if category:
        query = query.filter(Crop.category == category)
    
    # Season filter
    if season:
        query = query.filter(Crop.season == season)
    
    # Total count
    total = query.count()
    
    # Pagination
    crops = query.offset(skip).limit(limit).all()
    
    return {
        "total": total,
        "skip": skip,
        "limit": limit,
        "crops": crops
    }

@router.get("/stats")
def get_crop_stats(db: Session = Depends(get_db)):
    """Ekinlar statistikasi"""
    from sqlalchemy import func
    
    total = db.query(Crop).count()
    
    # Type bo'yicha
    by_type = db.query(
        Crop.type, 
        func.count(Crop.id).label('count')
    ).group_by(Crop.type).all()
    
    # Category bo'yicha
    by_category = db.query(
        Crop.category, 
        func.count(Crop.id).label('count')
    ).group_by(Crop.category).all()
    
    # Season bo'yicha
    by_season = db.query(
        Crop.season, 
        func.count(Crop.id).label('count')
    ).group_by(Crop.season).all()
    
    return {
        "total": total,
        "by_type": {t: c for t, c in by_type},
        "by_category": {cat: c for cat, c in by_category},
        "by_season": {s: c for s, c in by_season}
    }

@router.get("/{crop_id}")
def get_crop(crop_id: int, db: Session = Depends(get_db)):
    return db.query(Crop).filter(Crop.id == crop_id).first()
