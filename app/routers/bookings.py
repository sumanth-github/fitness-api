from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import List
from ..database import get_db
from ..models.booking import Booking
from ..models.class_model import FitnessClass
from ..models.user import User
from ..schemas.booking import BookingCreate, BookingResponse
from ..services.auth_service import get_current_user, require_member_or_above, require_admin

router = APIRouter(prefix="/api/v1", tags=["Bookings"])

@router.post("/book", response_model=BookingResponse)
def book_class(
    booking_data: BookingCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_member_or_above)
):
    """Book a slot in a fitness class (requires authentication)"""
    
    # Check if class exists
    fitness_class = db.query(FitnessClass).filter(
        FitnessClass.id == booking_data.class_id
    ).first()
    
    if not fitness_class:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Class not found"
        )
    
    # Check for duplicate booking by same user
    existing_booking = db.query(Booking).filter(
        Booking.user_id == current_user.id,
        Booking.class_id == booking_data.class_id
    ).first()
    
    if existing_booking:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="You have already booked this class"
        )
    
    # Check available slots (prevent overbooking)
    current_bookings = db.query(func.count(Booking.id)).filter(
        Booking.class_id == booking_data.class_id
    ).scalar()
    
    if current_bookings >= fitness_class.available_slots:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Class is fully booked"
        )
    
    # Create booking
    db_booking = Booking(
        user_id=current_user.id,
        class_id=booking_data.class_id,
        client_name=booking_data.client_name,
        client_email=booking_data.client_email
    )
    
    db.add(db_booking)
    db.commit()
    db.refresh(db_booking)
    
    return BookingResponse(
        id=db_booking.id,
        class_id=db_booking.class_id,
        client_name=db_booking.client_name,
        client_email=db_booking.client_email,
        booking_time=db_booking.booking_time
    )

@router.get("/bookings", response_model=List[BookingResponse])
def get_user_bookings(
    db: Session = Depends(get_db),
    current_user: User = Depends(require_member_or_above)
):
    """Get all bookings for the authenticated user"""
    bookings = db.query(Booking).filter(
        Booking.user_id == current_user.id
    ).all()
    
    result = []
    for booking in bookings:
        fitness_class = db.query(FitnessClass).filter(
            FitnessClass.id == booking.class_id
        ).first()
        
        result.append(BookingResponse(
            id=booking.id,
            class_id=booking.class_id,
            client_name=booking.client_name,
            client_email=booking.client_email,
            booking_time=booking.booking_time,
            fitness_class={
                "name": fitness_class.name,
                "dateTime": fitness_class.date_time,
                "instructor": fitness_class.instructor
            } if fitness_class else None
        ))
    
    return result

@router.get("/bookings/all", response_model=List[BookingResponse])
def get_all_bookings(
    db: Session = Depends(get_db),
    current_user: User = Depends(require_admin)  # Only admins can see all bookings
):
    """Get all bookings (admin only)"""
    bookings = db.query(Booking).all()
    return bookings