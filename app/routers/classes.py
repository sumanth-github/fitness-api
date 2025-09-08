from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from datetime import datetime
from ..database import get_db
from ..models.class_model import FitnessClass
from ..models.user import User
from ..schemas.class_schema import FitnessClassCreate, FitnessClassResponse
from ..services.auth_service import get_current_user, require_admin_or_instructor
from ..utils.timezone import convert_to_ist, get_ist_now

router = APIRouter(prefix="/api/v1", tags=["Classes"])

@router.post("/classes", response_model=FitnessClassResponse)
def create_class(
    class_data: FitnessClassCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_admin_or_instructor)  
):
    """Create a new fitness class (requires admin or instructor role)"""
    ist_datetime = convert_to_ist(class_data.dateTime)
    
    db_class = FitnessClass(
        name=class_data.name,
        date_time=ist_datetime,
        instructor=class_data.instructor,
        available_slots=class_data.availableSlots
    )
    
    db.add(db_class)
    db.commit()
    db.refresh(db_class)
    
    return FitnessClassResponse(
        id=db_class.id,
        name=db_class.name,
        dateTime=db_class.date_time,
        instructor=db_class.instructor,
        availableSlots=db_class.available_slots
    )

@router.get("/classes", response_model=List[FitnessClassResponse])
def get_upcoming_classes(db: Session = Depends(get_db)):
    """Get all upcoming fitness classes"""
    current_time = get_ist_now()
    
    classes = db.query(FitnessClass).filter(
        FitnessClass.date_time > current_time
    ).order_by(FitnessClass.date_time).all()
    
    return [
        FitnessClassResponse(
            id=cls.id,
            name=cls.name,
            dateTime=cls.date_time,
            instructor=cls.instructor,
            availableSlots=cls.available_slots
        )
        for cls in classes
    ]
