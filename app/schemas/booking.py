from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional

class BookingCreate(BaseModel):
    class_id: int
    client_name: str
    client_email: EmailStr

class BookingResponse(BaseModel):
    id: int
    class_id: int
    client_name: str
    client_email: str
    booking_time: datetime
    fitness_class: Optional[dict] = None
    
    class Config:
        from_attributes = True
