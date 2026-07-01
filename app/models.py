from sqlalchemy import Column, Integer, String, Boolean, Date, Time, ForeignKey
from app.database import Base
from sqlalchemy.orm import relationship


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)
    password = Column(String, nullable=False)
    role = Column(String, default="Employee")
    is_active = Column(Boolean, default=True)
    
class Room(Base):
    __tablename__ = "rooms"

    id = Column(Integer, primary_key=True, index=True)
    room_name = Column(String, nullable=False)
    capacity = Column(Integer, nullable=False)
    floor = Column(Integer, nullable=False)
    amenities = Column(String, nullable=True)
    is_available = Column(Boolean, default=True)
    is_deleted = Column(Boolean, default=False)    
    
class Booking(Base):
    __tablename__ = "bookings"

    id = Column(Integer, primary_key=True, index=True)
    room_id = Column(Integer, ForeignKey("rooms.id"))
    employee_id = Column(Integer, ForeignKey("users.id"))
    meeting_title = Column(String, nullable=False)
    booking_date = Column(Date, nullable=False)
    start_time = Column(Time, nullable=False)
    end_time = Column(Time, nullable=False)
    status = Column(String, default="Scheduled")

    room = relationship("Room")
    employee = relationship("User")    