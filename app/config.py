from decouple import config
from typing import Optional

class Settings:
    DATABASE_URL: str = config("DATABASE_URL", default="sqlite:///./fitness_booking.db")
    SECRET_KEY: str = config("SECRET_KEY", default="your-super-secret-jwt-key-change-this")
    ALGORITHM: str = config("ALGORITHM", default="HS256")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = config("ACCESS_TOKEN_EXPIRE_MINUTES", default=1440, cast=int)
    
    class Config:
        case_sensitive = True

settings = Settings()
