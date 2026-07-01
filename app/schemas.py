from pydantic import BaseModel, EmailStr


class UserRegister(BaseModel):
    name: str
    email: EmailStr
    password: str
    role: str = "Employee"


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str
    
class RoomCreate(BaseModel):
    room_name: str
    capacity: int
    floor: int
    amenities: str
    is_available: bool = True


class RoomUpdate(BaseModel):
    room_name: str
    capacity: int
    floor: int
    amenities: str
    is_available: bool


class RoomResponse(RoomCreate):
    id: int

    class Config:
        from_attributes = True    
        
from datetime import date, time

class BookingCreate(BaseModel):
    room_id: int
    employee_id: int
    meeting_title: str
    booking_date: date
    start_time: time
    end_time: time
    status: str = "Scheduled"


class BookingUpdate(BaseModel):
    room_id: int
    employee_id: int
    meeting_title: str
    booking_date: date
    start_time: time
    end_time: time
    status: str


class BookingResponse(BookingCreate):
    id: int

    class Config:
        from_attributes = True        