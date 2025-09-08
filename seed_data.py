import asyncio
from datetime import datetime, timedelta
from app.database import SessionLocal
from app.models.user import User, UserRole
from app.models.class_model import FitnessClass
from app.utils.security import get_password_hash
from app.utils.timezone import get_ist_now

def create_sample_data():
    db = SessionLocal()
    
    try:
        # Check if data already exists
        if db.query(User).count() > 0:
            print("Sample data already exists. Skipping creation.")
            return
            
        print("Creating sample data...")
        
        # Create admin user
        admin = User(
            name="Admin User",
            email="admin@example.com",
            hashed_password=get_password_hash("admin123"),
            role=UserRole.ADMIN
        )
        db.add(admin)
        
        # Create instructor user
        instructor = User(
            name="John Instructor",
            email="instructor@example.com",
            hashed_password=get_password_hash("instructor123"),
            role=UserRole.INSTRUCTOR
        )
        db.add(instructor)
        
        # Create regular member with explicit role
        member = User(
            name="Jane Member",
            email="member@example.com",
            hashed_password=get_password_hash("member123"),
            role=UserRole.MEMBER
        )
        db.add(member)

        # Create additional sample users (default to MEMBER role)
        additional_users_data = [
            {"name": "John Doe", "email": "john@example.com", "password": "password123"},
            {"name": "Jane Smith", "email": "jane@example.com", "password": "password123"},
        ]
        
        for user_data in additional_users_data:
            user = User(
                name=user_data["name"],
                email=user_data["email"],
                hashed_password=get_password_hash(user_data["password"]),
                role=UserRole.MEMBER  # Default role for additional users
            )
            db.add(user)
        
        # Create sample fitness classes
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
        
        # Success messages with clear role information
        print("Sample data created successfully!")
        print("\nTest Users Created:")
        print("Admin: admin@example.com / admin123 (can manage everything)")
        print("Instructor: instructor@example.com / instructor123 (can create classes)")
        print("Member: member@example.com / member123 (can book classes)")
        print("John Doe: john@example.com / password123 (member)")
        print("Jane Smith: jane@example.com / password123 (member)")
        print("\nFitness Classes Created:")
        print("   Morning Yoga (15 slots)")
        print("   HIIT Workout (10 slots)")
        print("   Zumba Dance (20 slots)")
        print("\nTest Scenarios:")
        print("   - Login as admin/instructor to create classes")
        print("   - Login as any user to book classes")
        print("   - Try member login to create class (should fail)")
        
    except Exception as e:
        print(f"Error creating sample data: {e}")
        db.rollback()
    finally:
        db.close()


if __name__ == "__main__":
    create_sample_data()