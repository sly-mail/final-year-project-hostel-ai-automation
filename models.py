
from flask_login import UserMixin
from sqlalchemy.orm import relationship
from extensions import db
from datetime import datetime


class Hostel(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), unique=True, nullable=False)
    room_start = db.Column(db.Integer, nullable=False)
    room_end = db.Column(db.Integer, nullable=False)
    floors = db.Column(db.String(20), nullable=False)
    gender = db.Column(db.String(20), nullable=False)
    campus = db.Column(db.String(100), nullable=False)
    
    rooms = relationship('Rooms', back_populates='hostel_obj', cascade="all, delete-orphan")
    roomtypes = relationship('Roomtypes', back_populates='hostel', cascade="all, delete-orphan")
    allocations = relationship('Allocations', back_populates='hostel', cascade="all, delete-orphan")
    maintenance_requests = relationship('Maintenance', back_populates='hostel', cascade="all, delete-orphan")
    feedback_items = relationship('Feedback', back_populates='hostel', cascade="all, delete-orphan")

class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)
    matric_number = db.Column(db.String(20), unique=True, nullable=False)
    is_admin = db.Column(db.Boolean, default=False)

    allocations = relationship('Allocations', foreign_keys='Allocations.student_id', back_populates='user', cascade="all, delete-orphan")
    maintenance_requests = relationship('Maintenance', back_populates='user', cascade="all, delete-orphan")
    feedback_items = relationship('Feedback', back_populates='user', cascade="all, delete-orphan")

class Roomtypes(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)
    hostel_id = db.Column(db.Integer, db.ForeignKey('hostel.id'), nullable=False)
    capacity = db.Column(db.Integer, nullable=False)
    
    hostel = relationship('Hostel', back_populates='roomtypes')
    rooms = relationship('Rooms', back_populates='room_type', cascade="all, delete-orphan")

class Rooms(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)
    hostel_id = db.Column(db.Integer, db.ForeignKey('hostel.id'), nullable=False)
    room_type_id = db.Column(db.Integer, db.ForeignKey('roomtypes.id'), nullable=False)
    
    hostel_obj = relationship('Hostel', back_populates='rooms')
    room_type = relationship('Roomtypes', back_populates='rooms')
    bedspaces = relationship('Bedspaces', back_populates='room', cascade="all, delete-orphan")
    allocations = relationship('Allocations', back_populates='room', cascade="all, delete-orphan")

class Bedspaces(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)
    room_id = db.Column(db.Integer, db.ForeignKey('rooms.id'), nullable=False)
    available = db.Column(db.Boolean, default=True)
    
    room = relationship('Rooms', back_populates='bedspaces')
    allocation = relationship('Allocations', back_populates='bedspace', uselist=False, cascade="all, delete-orphan")

class Allocations(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    room_id = db.Column(db.Integer, db.ForeignKey('rooms.id'), nullable=False)
    bedspace_id = db.Column(db.Integer, db.ForeignKey('bedspaces.id'), unique=True, nullable=False)
    hostel_id = db.Column(db.Integer, db.ForeignKey('hostel.id'), nullable=False)
    allocation_date = db.Column(db.DateTime, default=datetime.utcnow)
    
    user = relationship('User', foreign_keys=[student_id], back_populates='allocations')
    room = relationship('Rooms', back_populates='allocations')
    bedspace = relationship('Bedspaces', back_populates='allocation')
    hostel = relationship('Hostel', back_populates='allocations')

class Maintenance(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    hostel_id = db.Column(db.Integer, db.ForeignKey('hostel.id'), nullable=False)
    title = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text, nullable=False)
    status = db.Column(db.String(20), default='Pending') # e.g., Pending, In Progress, Resolved
    reported_date = db.Column(db.DateTime, default=datetime.utcnow)

    user = relationship('User', back_populates='maintenance_requests')
    hostel = relationship('Hostel', back_populates='maintenance_requests')

class Feedback(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    hostel_id = db.Column(db.Integer, db.ForeignKey('hostel.id'), nullable=False)
    title = db.Column(db.String(100), nullable=False)
    comment = db.Column(db.Text, nullable=False)
    rating = db.Column(db.Integer, nullable=False) # e.g., 1 to 5 stars
    submitted_date = db.Column(db.DateTime, default=datetime.utcnow)

    user = relationship('User', back_populates='feedback_items')
    hostel = relationship('Hostel', back_populates='feedback_items')