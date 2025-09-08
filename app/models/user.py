from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from ..database import Base
from enum import Enum as PyEnum

class UserRole(str,PyEnum):
    ADMIN = "admin"
    INSTRUCTOR = "instructor"
    MEMBER = "member"

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    role = Column(String, default=UserRole.MEMBER.value)
    bookings = relationship("Booking", back_populates="user")
