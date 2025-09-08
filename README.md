# fitness-api# 🏋️ Fitness Studio Booking API

A comprehensive RESTful API for managing fitness class bookings, built with FastAPI and SQLAlchemy.

## 🌟 Features

- **User Authentication**: JWT-based secure authentication system
- **Class Management**: Create and view fitness classes
- **Booking System**: Book classes with overbooking prevention
- **Timezone Support**: All times stored and managed in IST
- **Input Validation**: Comprehensive request validation with Pydantic
- **Auto Documentation**: Interactive API docs with Swagger UI

## 🛠️ Tech Stack

- **Framework**: FastAPI
- **Database**: SQLite (development) / PostgreSQL (production ready)
- **ORM**: SQLAlchemy with Alembic migrations
- **Authentication**: JWT tokens with bcrypt password hashing
- **Validation**: Pydantic schemas
- **Testing**: Pytest with TestClient

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- pip or pipenv

### Installation

1. **Clone the repository**
