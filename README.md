# 🏋️ Fitness Studio Booking API

A modern, production-ready REST API for managing fitness class bookings, built with **FastAPI**, **SQLAlchemy**, and **JWT authentication**. This backend powers sign-up, class creation, booking, and user-specific queries for a fictional fitness studio.

***

## 📖 Project Overview

The Fitness Studio Booking API enables users to:
- **Sign up and log in** with secure authentication
- **Create and list fitness classes** (Yoga, Zumba, HIIT, etc.)
- **Book slots** for upcoming classes
- **View personal bookings** for authenticated users

All times are stored in **IST**, with robust validation, proper error handling, and bonus production features like token expiration, full documentation, and Docker containerization.

***

## 🛠️ Setup Instructions

### 1️⃣ **Clone the Repository**

```bash
git clone https://github.com/sumanth-github/fitness-api.git
cd fitness-api
```

### 2️⃣ **Environment Setup**

#### Using Python Virtual Environment

```bash
python -m venv venv
source venv/bin/activate                  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

#### Using Docker (Production-Ready Deployment)

```bash
docker-compose up --build
```

### 3️⃣ **Seed the Database**

Runs once to create sample users & classes:

```bash
python seed_data.py
```

***

## ▶️ How to Run Locally

#### With Python/Uvicorn

```bash
uvicorn app.main:app --reload
```
Browse API docs at: [http://localhost:8000/docs](http://localhost:8000/docs)

#### With Docker

```bash
docker-compose up --build
```
The API is served at [http://localhost:8000](http://localhost:8000)

***

## 🔗 API Usage (cURL & Postman Samples)

### 🔐 **Sign Up**

```bash
curl -X POST "http://localhost:8000/api/v1/signup" \
  -H "Content-Type: application/json" \
  -d '{"name": "Alice", "email": "alice@example.com", "password": "mypassword"}'
```

### 🔑 **Login**

```bash
curl -X POST "http://localhost:8000/api/v1/login" \
  -H "Content-Type: application/json" \
  -d '{"email": "alice@example.com", "password": "mypassword"}'
```
> **Response:** includes `"access_token"` for authenticated requests.

### 🧘 **List Upcoming Classes**

```bash
curl -X GET "http://localhost:8000/api/v1/classes"
```

### ➕ **Create a Class** (Authenticated)

```bash
curl -X POST "http://localhost:8000/api/v1/classes" \
  -H "Authorization: Bearer <ACCESS_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Advanced HIIT",
    "dateTime": "2025-09-12T10:00:00Z",
    "instructor": "Trainer Joe",
    "availableSlots": 12
  }'
```

### 📅 **Book a Class** (Authenticated)

```bash
curl -X POST "http://localhost:8000/api/v1/book" \
  -H "Authorization: Bearer <ACCESS_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{
    "class_id": 1,
    "client_name": "Alice",
    "client_email": "alice@example.com"
  }'
```

### 📄 **View Own Bookings** (Authenticated)

```bash
curl -X GET "http://localhost:8000/api/v1/bookings" \
  -H "Authorization: Bearer <ACCESS_TOKEN>"
```

***

## 🧪 **Testing via Postman**

1. Import [http://localhost:8000/openapi.json](http://localhost:8000/openapi.json) to your Postman collection.
2. Use the **"Authorization"** header with value: `Bearer <ACCESS_TOKEN>` for protected endpoints.

***

## 📚 Documentation

- Automatic Swagger UI: [http://localhost:8000/docs](http://localhost:8000/docs)
- ReDoc alternative: [http://localhost:8000/redoc](http://localhost:8000/redoc)

***

## 📦 Tech Stack

- **Backend Framework:** FastAPI
- **Database:** SQLite (dev) / PostgreSQL (prod-ready)
- **ORM:** SQLAlchemy
- **Authentication:** JWT token-based
- **Containerization:** Docker, docker-compose

***
