from fastapi import FastAPI
from app.database import Base, engine
from app.routes import auth, rooms, bookings

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Meeting Room Booking System")

app.include_router(auth.router)

app.include_router(rooms.router)

app.include_router(bookings.router)


@app.get("/")
def root():
    return {"message": "Meeting Room Booking System API"}