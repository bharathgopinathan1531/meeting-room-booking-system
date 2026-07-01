CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name VARCHAR(100),
    email VARCHAR(100) UNIQUE,
    password VARCHAR(255),
    role VARCHAR(20)
);

CREATE TABLE rooms (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    room_name VARCHAR(100),
    capacity INTEGER,
    floor INTEGER,
    amenities TEXT,
    is_available BOOLEAN,
    is_deleted BOOLEAN DEFAULT 0
);

CREATE TABLE bookings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    room_id INTEGER,
    employee_id INTEGER,
    meeting_title VARCHAR(200),
    booking_date DATE,
    start_time TIME,
    end_time TIME,
    status VARCHAR(30),
    FOREIGN KEY(room_id) REFERENCES rooms(id),
    FOREIGN KEY(employee_id) REFERENCES users(id)
);