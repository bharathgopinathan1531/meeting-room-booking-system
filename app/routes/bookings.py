from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app import models, schemas
from app.dependencies import get_current_user

router = APIRouter(
    prefix="/bookings",
    tags=["Bookings"]
)

@router.post("/")
def create_booking(
    booking: schemas.BookingCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    room = db.query(models.Room).filter(
        models.Room.id == booking.room_id,
        models.Room.is_deleted == False
    ).first()

    if not room:
        raise HTTPException(status_code=404, detail="Room not found")

    employee = db.query(models.User).filter(
        models.User.id == booking.employee_id
    ).first()

    if not employee:
        raise HTTPException(status_code=404, detail="Employee not found")

    # Employee can create booking only for themselves
    if current_user.role == "Employee":
        booking.employee_id = current_user.id

    if booking.start_time >= booking.end_time:
        raise HTTPException(status_code=400, detail="Invalid booking time")

    overlap = db.query(models.Booking).filter(
        models.Booking.room_id == booking.room_id,
        models.Booking.booking_date == booking.booking_date,
        models.Booking.start_time < booking.end_time,
        models.Booking.end_time > booking.start_time
    ).first()

    if overlap:
        raise HTTPException(
            status_code=400,
            detail="Room already booked for this time"
        )

    new_booking = models.Booking(**booking.model_dump())

    db.add(new_booking)
    db.commit()
    db.refresh(new_booking)

    return new_booking

@router.get("/")
def get_bookings(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
    booking_date: str = None,
    room_id: int = None,
    meeting_title: str = None,
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1)
):
    query = db.query(models.Booking)

    if current_user.role == "Employee":
        query = query.filter(
            models.Booking.employee_id == current_user.id
        )

    if booking_date:
        query = query.filter(models.Booking.booking_date == booking_date)

    if room_id:
        query = query.filter(models.Booking.room_id == room_id)

    if meeting_title:
        query = query.filter(
            models.Booking.meeting_title.ilike(f"%{meeting_title}%")
        )

    skip = (page - 1) * limit

    return query.offset(skip).limit(limit).all()


@router.get("/history/{room_id}")
def booking_history(
    room_id: int,
    db: Session = Depends(get_db)
):
    history = db.query(models.Booking).filter(
        models.Booking.room_id == room_id
    ).all()

    return history


@router.put("/{booking_id}")
def update_booking(
    booking_id: int,
    updated: schemas.BookingUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    booking = db.query(models.Booking).filter(
        models.Booking.id == booking_id
    ).first()

    if not booking:
        raise HTTPException(status_code=404, detail="Booking not found")

    # Employee can update only their own booking
    if current_user.role == "Employee" and booking.employee_id != current_user.id:
        raise HTTPException(
            status_code=403,
            detail="You can update only your own booking"
        )

    if updated.start_time >= updated.end_time:
        raise HTTPException(status_code=400, detail="Invalid booking time")

    overlap = db.query(models.Booking).filter(
        models.Booking.room_id == updated.room_id,
        models.Booking.booking_date == updated.booking_date,
        models.Booking.id != booking_id,
        models.Booking.start_time < updated.end_time,
        models.Booking.end_time > updated.start_time
    ).first()

    if overlap:
        raise HTTPException(
            status_code=400,
            detail="Room already booked for this time"
        )

    for key, value in updated.model_dump().items():
        setattr(booking, key, value)

    db.commit()
    db.refresh(booking)

    return booking


@router.delete("/{booking_id}")
def delete_booking(
    booking_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    booking = db.query(models.Booking).filter(
        models.Booking.id == booking_id
    ).first()

    if not booking:
        raise HTTPException(status_code=404, detail="Booking not found")

    # Employee can delete only their own booking
    if current_user.role == "Employee" and booking.employee_id != current_user.id:
        raise HTTPException(
            status_code=403,
            detail="You can delete only your own booking"
        )

    db.delete(booking)
    db.commit()

    return {"message": "Booking deleted successfully"}