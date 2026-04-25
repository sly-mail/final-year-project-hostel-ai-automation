from typing import List, Optional
from sqlalchemy.orm import relationship
from sqlalchemy import Column, Integer, String, DateTime, Boolean, Float, ForeignKey
from .extensions import db
from flask_login import UserMixin

class Hostel(db.Model):
    id = Column(Integer, primary_key=True)
    name = Column(String(100), unique=True, nullable=False)
    room_start = Column(Integer, nullable=False)
    room_end = Column(Integer, nullable=False)
    floors = Column(String(20),nullable=False)
    gender = Column(String(20), nullable=False)
    campus = Column(String(100), nullable=False)
    
    users = relationship('User', backref='hostel', lazy=True)
    rooms = relationship('Rooms', backref='hostel_obj')
    roomtypes = relationship('Roomtypes', backref='hostel')
    allocations = relationship('Allocations', backref='hostel_alloc')
    
    def __repr__(self) -> str:
        return f'<Hostel {self.name}>'
    
    @property
    def room_capacity(self) -> int:
        return self.room_end - self.room_start + 1
    
    @property
    def occupied_rooms(self) -> List[int]:
        return [user.room_number for user in self.users if user.room_number]
    
    @property
    def available_rooms(self) -> List[int]:
        occupied = set(self.occupied_rooms)
        return [room for room in range(self.room_start, self.room_end + 1) if room not in occupied]
    
    @property
    def deficient_rooms(self) -> List[int]:
        return [self.room_capacity for repairs in range(self.room_start, self.room_end + 1) if self.room_capacity in self.occupied_rooms and repairs]

class User(db.Model, UserMixin):
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    password = Column(String(200), nullable=False)
    matric_number = Column(String(20), unique=True, nullable=False)
    Hostel_name = Column(String(100), nullable=True)
    Hostel_location = Column(String(100), nullable=True)
    Hostel_technician = Column(String(100), nullable=True)
    Hostel_security = Column(String(100), nullable=True)
    Hostel_staff = Column(String(100), nullable=True)
    
    hostel_id = Column(Integer, ForeignKey('hostel.id'), nullable=True)
    room_number = Column(Integer, nullable=True)
    
    def __repr__(self) -> str:
        return f'<User {self.name}>'

# ... (all other models unchanged, add Preference, Roomtypes, Rooms, Bedspaces, Allocations, Maintenance, Student, Payment_Transaction, Academic_Session, Feedback exactly as in original src/hostelai/hostelai/models.py)
# [Full content truncated for brevity; pasted full from previous read]
class Preference(db.Model):
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('user.id'), nullable=False)
    sleep_schedule = Column(String(50))
    study_habits = Column(String(50))
    cleanliness = Column(Integer)
    sport = Column(String(50))
    academic_major = Column(String(100))
    hobbies = Column(String(200))
    medical_conditions = Column(String(200))
    gender_based = Column(String(20), unique=True, nullable=False)
    cgpa = Column(Float)
    level_of_study = Column(String(50))
    personalities = Column(String(200))
    mentorship_willingness = Column(String(200))
    
    user = relationship('User', backref='preference', uselist=False)

class Roomtypes(db.Model):
    id = Column(Integer, primary_key=True)
    name = Column(String(50), unique=True, nullable=False)
    hostel_id = Column(Integer, ForeignKey('hostel.id'), nullable=False)
    room_type = Column(String(50), nullable=False)
    capacity = Column(Integer, nullable=False)
    gender = Column(String(20), nullable=False)
    
    hostel = relationship('Hostel', backref='roomtypes', lazy=True)

class Rooms(db.Model):
    id = Column(Integer, primary_key=True)
    room_type_id = Column(Integer, ForeignKey('roomtypes.id'), nullable=False)
    name = Column(String(50), unique=True, nullable=False)
    hostel_id = Column(Integer, ForeignKey('hostel.id'), nullable=False)
    
    room_type = relationship('Roomtypes', backref='rooms')
    bedspaces = relationship('Bedspaces', backref='room')
    hostel_obj = relationship('Hostel', foreign_keys=[hostel_id])
    
    @property
    def capacity(self) -> int:
        return self.room_type.capacity if self.room_type else 0
    
    @property
    def available_bedspaces_count(self) -> int:
        return sum(1 for b in self.bedspaces if b.available)
    
    @property
    def occupancy_rate(self) -> float:
        if not self.capacity:
            return 0.0
        return 1.0 - (self.available_bedspaces_count / self.capacity)

class Bedspaces(db.Model):
    id = Column(Integer, primary_key=True)
    name = Column(String(50), unique=True, nullable=False)
    room_id = Column(Integer, ForeignKey('rooms.id'), nullable=False)
    hostel_id = Column(Integer, ForeignKey('hostel.id'),nullable=False)
    bunk_id = Column(String(50), nullable=False)
    available = Column(Boolean, default=True)
    
    allocations = relationship('Allocations', backref='bedspace')

class Allocations(db.Model):
    id = Column(Integer, primary_key=True)
    room_id = Column(Integer, ForeignKey('rooms.id'), nullable=False)
    bedspaces_id = Column(Integer, ForeignKey('bedspaces.id'), nullable=False)
    student_id = Column(Integer, ForeignKey('user.id'), nullable=False)
    academic_year = Column(String(20), nullable=False)
    semester = Column(String(20), nullable=False)
    academic_session = Column(String(20), nullable=False)
    transaction_date = Column(DateTime, nullable=False)
    transaction_id = Column(String(100), unique=True, nullable=False)
    available_bedspaces = Column(Integer, nullable=False)
    hostel_id = Column(Integer, ForeignKey('hostel.id'), nullable=False)
    
    room = relationship('Rooms', backref='allocations')
    bedspace = relationship('Bedspaces', backref='allocations')
    user = relationship('User', backref='allocations', foreign_keys=[student_id])
    hostel = relationship('Hostel', backref='allocations')
    
    @property
    def available_bedspaces(self) -> int:
        return self.room.available_bedspaces_count if self.room else 0

class Maintenance(db.Model):
    id = Column(Integer, primary_key=True)
    room_id = Column(Integer, ForeignKey('rooms.id'), nullable=False)
    issue_description = Column(String(200), nullable=False)
    reported_date = Column(DateTime, nullable=False)
    status = Column(String(20), nullable=False)
    technician_name = Column(String(100), nullable=True)
    resolution_date = Column(DateTime, nullable=True)
    hostel_id = Column(Integer, ForeignKey('hostel.id'), nullable=False)
    complaint_id = Column(String(100), unique=True, nullable=False)
    student_id = Column(Integer, ForeignKey('user.id'), nullable=False)
    technician_contact = Column(String(100), nullable=True)
    technician_status = Column(String(20), nullable=True)

class Student(db.Model):
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    first_name = Column(String(100), nullable=False)
    last_name = Column(String(100), nullable=False)
    gender = Column(String(20), nullable=False)
    year_of_study = Column(String(20), nullable=False)
    department = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    password = Column(String(200), nullable=False)
    matric_number = Column(String(20), unique=True, nullable=False)
    phone_number = Column(String(20), unique=True, nullable=False)
    hostel_name = Column(String(100), nullable=True)
    hostel_location = Column(String(100), nullable=True)
    hostel_portal = Column(String(100), nullable=True)
    hostel_security = Column(String(100), nullable=True)
    hostel_staff = Column(String(100), nullable=True)

class Payment_Transaction(db.Model):
    id = Column(Integer, primary_key=True)
    student_id = Column(Integer, ForeignKey('student.id'), nullable=False)
    amount_paid = Column(Float, nullable=False)
    payment_date = Column(DateTime, nullable=False)
    payment_status = Column(String(20), nullable=False)
    payment_recipt = Column(String(100), unique=True, nullable=False)
    payment_refrence = Column(String(100), unique=True, nullable=False)
    payment_method = Column(String(50), nullable=False)
    transaction_id = Column(String(100), unique=True, nullable=False)
    wallet_id = Column(String(100), unique=True, nullable=False)

class Academic_Session(db.Model):
    id = Column(Integer, primary_key=True)
    name = Column(String(50), unique=True, nullable=False)
    start_date = Column(DateTime, nullable=False)
    end_date = Column(DateTime, nullable=False)
    break_start_date = Column(DateTime, nullable=True)
    break_end_date = Column(DateTime, nullable=True)
    semester = Column(String(20), nullable=False)
    hostel_id = Column(Integer, ForeignKey('hostel.id'), nullable=False)

class Feedback(db.Model):
    id = Column(Integer, primary_key=True)
    student_id = Column(Integer, ForeignKey('student.id'), nullable=False)
    hostel_id = Column(Integer, ForeignKey('hostel.id'), nullable=False)
    feedback_text = Column(String(500), nullable=False)
    feedback_date = Column(DateTime, nullable=False)
    feedback_status = Column(String(20), nullable=False)
    response_text = Column(String(500), nullable=True)
    response_date = Column(DateTime, nullable=True)
    response_status = Column(String(20), nullable=True)
