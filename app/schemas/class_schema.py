from pydantic import BaseModel
from datetime import datetime

class FitnessClassCreate(BaseModel):
    name: str
    dateTime: datetime
    instructor: str
    availableSlots: int

class FitnessClassResponse(BaseModel):
    id: int
    name: str
    dateTime: datetime
    instructor: str
    availableSlots: int
    
    class Config:
        from_attributes = True
