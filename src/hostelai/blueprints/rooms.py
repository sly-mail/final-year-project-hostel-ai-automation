import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from typing import Optional
from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from ..models import db, Rooms, Bedspaces, Hostel

rooms = Blueprint('rooms', __name__, url_prefix='/rooms')

@rooms.route('/')
def list_rooms() -> str:
    """List all rooms"""
    all_rooms = Rooms.query.all()
    room_stats = []
    for room in all_rooms:
        room_stats.append({
            'room': room,
            'hostel': room.hostel_obj,
            'capacity': room.capacity,
            'occupancy_rate': f"{room.occupancy_rate * 100:.1f}%",
            'available_beds': room.available_bedspaces_count
        })
    return render_template('rooms/list_rooms.html', rooms=room_stats)

@rooms.route('/<int:room_id>')
def room_detail(room_id: int) -> str:
    """View detailed information about a specific room"""
    room = Rooms.query.get_or_404(room_id)
    bedspaces = Bedspaces.query.filter_by(room_id=room_id).all()
    
    return render_template('rooms/room_detail.html',
                         room=room,
                         bedspaces=bedspaces,
                         total_capacity=room.capacity,
                         available_beds=room.available_bedspaces_count)

@rooms.route('/<int:room_id>/bedspaces')
def room_bedspaces(room_id: int) -> str:
    """View all bedspaces in a room"""
    room = Rooms.query.get_or_404(room_id)
    bedspaces = Bedspaces.query.filter_by(room_id=room_id).all()
    
    bedspace_info = []
    for bedspace in bedspaces:
        allocated_to = None
        if not bedspace.available and bedspace.allocations:
            allocation = bedspace.allocations[0]
            allocated_to = allocation.user
        
        bedspace_info.append({
            'bedspace': bedspace,
            'allocated_to': allocated_to,
            'status': 'Available' if bedspace.available else 'Occupied'
        })
    
    return render_template('rooms/bedspaces.html',
                         room=room,
                         bedspaces=bedspace_info)

@rooms.route('/<int:room_id>/stats')
def room_stats(room_id: int) -> str:
    """View statistics for a room"""
    room = Rooms.query.get_or_404(room_id)
    
    stats = {
        'total_capacity': room.capacity,
        'available_beds': room.available_bedspaces_count,
        'occupied_beds': room.capacity - room.available_bedspaces_count,
        'occupancy_rate': f"{room.occupancy_rate * 100:.1f}%",
        'room_type': room.room_type.name if room.room_type else 'N/A',
        'hostel': room.hostel_obj
    }
    
    return render_template('rooms/room_stats.html', room=room, stats=stats)
