import asyncio
from datetime import datetime, timedelta
from app.database import SessionLocal
from app.models.user import User
from app.models.class_model import FitnessClass
from app.utils.security import get_password_hash
from app.utils.timezone import get_ist_now

def create_sample_data():
    db = SessionLocal()
    
    try:
        # Create sample users
        users_data = [
            {"name": "John Doe", "email": "john@example.com", "password": "password123"},
            {"name": "Jane Smith", "email": "jane@example.com", "password": "password123"},
        ]
        
        for user_data in users_data:
            existing_user = db.query(User).filter(User.email == user_data["email"]).first()
            if not existing_user:
                user = User(
                    name=user_data["name"],
                    email=user_data["email"],
                    hashed_password=get_password_hash(user_data["password"])
                )
                db.add(user)
        
        # Create sample classes
        now = get_ist_now()
        classes_data = [
            {
                "name": "Morning Yoga",
                "date_time": now + timedelta(days=1, hours=8),
                "instructor": "Sarah Wilson",
                "available_slots": 15
            },
            {
                "name": "HIIT Workout",
                "date_time": now + timedelta(days=2, hours=18),
                "instructor": "Mike Johnson",
                "available_slots": 10
            },
            {
                "name": "Zumba Dance",
                "date_time": now + timedelta(days=3, hours=19),
                "instructor": "Maria Garcia",
                "available_slots": 20
            }
        ]
        
        for class_data in classes_data:
            fitness_class = FitnessClass(**class_data)
            db.add(fitness_class)
        
        db.commit()
        print("Sample data created successfully!")
        
    except Exception as e:
        print(f"Error creating sample data: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    create_sample_data()
