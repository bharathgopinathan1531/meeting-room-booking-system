from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app import models, schemas
from app.role_checker import admin_only

router = APIRouter(
    prefix="/rooms",
    tags=["Rooms"]
)


@router.post("/",
             dependencies=[Depends(admin_only)])
def create_room(room: schemas.RoomCreate, db: Session = Depends(get_db)):
    new_room = models.Room(**room.model_dump())
    db.add(new_room)
    db.commit()
    db.refresh(new_room)
    return new_room


@router.get("/",
            dependencies=[Depends(admin_only)])
def get_rooms(db: Session = Depends(get_db)):
    return db.query(models.Room).filter(
        models.Room.is_deleted == False
    ).all()


@router.get("/{room_id}",
            dependencies=[Depends(admin_only)])
def get_room(room_id: int, db: Session = Depends(get_db)):
    room = db.query(models.Room).filter(
        models.Room.id == room_id,
        models.Room.is_deleted == False
    ).first()

    if not room:
        raise HTTPException(status_code=404, detail="Room not found")

    return room


@router.put("/{room_id}",
            dependencies=[Depends(admin_only)])
def update_room(room_id: int, updated_room: schemas.RoomUpdate, db: Session = Depends(get_db)):
    room = db.query(models.Room).filter(
        models.Room.id == room_id,
        models.Room.is_deleted == False
    ).first()

    if not room:
        raise HTTPException(status_code=404, detail="Room not found")

    for key, value in updated_room.model_dump().items():
        setattr(room, key, value)

    db.commit()
    db.refresh(room)

    return room


@router.delete("/{room_id}",
               dependencies=[Depends(admin_only)])
def delete_room(room_id: int, db: Session = Depends(get_db)):
    room = db.query(models.Room).filter(
        models.Room.id == room_id,
        models.Room.is_deleted == False
    ).first()

    if not room:
        raise HTTPException(status_code=404, detail="Room not found")

    room.is_deleted = True
    db.commit()

    return {"message": "Room deleted successfully"}