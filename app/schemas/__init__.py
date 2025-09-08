from .user import UserCreate, UserLogin, UserResponse, Token
from .class_schema import FitnessClassCreate, FitnessClassResponse
from .booking import BookingCreate, BookingResponse

__all__ = [
    "UserCreate", "UserLogin", "UserResponse", "Token",
    "FitnessClassCreate", "FitnessClassResponse",
    "BookingCreate", "BookingResponse"
]
