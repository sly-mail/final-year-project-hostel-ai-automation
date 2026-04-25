import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from typing import Optional, List
from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from ..models import db, Hostel, Rooms, Bedspaces

hostels = Blueprint('hostels', __name__, url_prefix='/hostels')

@hostels.route('/')
def list_hostels() -> str:
    """List all hostels available"""
    all_hostels = Hostel.query.all()
    return render_template('hostels/list_hostels.html', hostels=all_hostels)

@hostels.route('/<int:hostel_id>')
def hostel_detail(hostel_id: int) -> str:
    """View detailed information about a specific hostel"""
    hostel = Hostel.query.get_or_404(hostel_id)
    rooms = Rooms.query.filter_by(hostel_id=hostel_id).all()
    
    return render_template('hostels/hostel_detail.html', 
                         hostel=hostel, 
                         rooms=rooms,
                         total_rooms=len(rooms),
                         occupied_count=len(hostel.occupied_rooms),
                         available_count=len(hostel.available_rooms))

@hostels.route('/<int:hostel_id>/rooms')
def hostel_rooms(hostel_id: int) -> str:
    """View all rooms in a specific hostel"""
    hostel = Hostel.query.get_or_404(hostel_id)
    rooms = Rooms.query.filter_by(hostel_id=hostel_id).all()
    
    room_data = []
    for room in rooms:
        room_data.append({
            'room': room,
            'occupancy_rate': f"{room.occupancy_rate * 100:.1f}%",
            'available_beds': room.available_bedspaces_count,
            'total_capacity': room.capacity
        })
    
    return render_template('hostels/hostel_rooms.html', 
                         hostel=hostel,
                         room_data=room_data)

@hostels.route('/<int:hostel_id>/availability')
def hostel_availability(hostel_id: int) -> str:
    """View availability statistics for a hostel"""
    hostel = Hostel.query.get_or_404(hostel_id)
    
    availability_stats = {
        'total_rooms': hostel.room_capacity,
        'occupied_rooms': len(hostel.occupied_rooms),
        'available_rooms': len(hostel.available_rooms),
        'occupancy_percentage': (len(hostel.occupied_rooms) / hostel.room_capacity * 100) if hostel.room_capacity > 0 else 0
    }
    
    return render_template('hostels/availability.html',
                         hostel=hostel,
                         stats=availability_stats)
