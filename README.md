# Meeting Room Booking System

A FastAPI-based backend application to manage meeting rooms and employee bookings with JWT Authentication and Role-Based Authorization.

---

## Features

- User Registration
- User Login (JWT Authentication)
- Admin & Employee Roles
- Room Management
- Booking Management
- Booking History
- Search & Filter
- Pagination
- Validation
- Role-Based Authorization

---

## Tech Stack

- Python 3.9+
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic
- JWT Authentication
- Uvicorn

---

## Project Structure

```
meeting-room-booking-system/
│
├── app/
│   ├── routes/
│   ├── services/
│   ├── models.py
│   ├── schemas.py
│   ├── auth.py
│   ├── oauth2.py
│   ├── dependencies.py
│   ├── role_checker.py
│   ├── utils.py
│   └── database.py
│
├── tests/
├── main.py
├── requirements.txt
├── Dockerfile
├── schema.sql
├── README.md
└── .gitignore
```

---

## Installation

Create Virtual Environment

```bash
python -m venv venv
```

Activate Environment

Windows

```bash
venv\Scripts\activate
```

Install Packages

```bash
pip install -r requirements.txt
```

Run Project

```bash
uvicorn main:app --reload
```

Swagger UI

```
http://127.0.0.1:8000/docs
```

---

## API Endpoints

### Authentication

- POST /auth/register
- POST /auth/login

### Rooms

- POST /rooms
- GET /rooms
- GET /rooms/{id}
- PUT /rooms/{id}
- DELETE /rooms/{id}

### Bookings

- POST /bookings
- GET /bookings
- GET /bookings/{id}
- PUT /bookings/{id}
- DELETE /bookings/{id}

---

## Author

**Bharath G**