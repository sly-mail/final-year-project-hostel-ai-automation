import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from typing import Optional
from flask import Blueprint, render_template
from flask_login import login_required, current_user
from ..models import db, Hostel, Allocations, User

main = Blueprint('main', __name__)

@main.route('/')
def home() -> str:
    return render_template('home.html')

@main.route('/about')
def about() -> str:
    return render_template('about.html')

@main.route('/help')
def help() -> str:
    return render_template('help.html')

@main.route('/dashboard')
@login_required
def dashboard() -> str:
    # Get user's current allocation if any
    user_allocation = Allocations.query.filter_by(student_id=current_user.id).first()
    user_stats = {
        'hostel': current_user.hostel.name if current_user.hostel else 'Not assigned',
        'room': current_user.room_number or 'Not assigned',
        'has_allocation': user_allocation is not None,
        'allocation': user_allocation
    }
    
    return render_template('dashboard.html', stats=user_stats)

@main.route('/admin')
@login_required
def admin_dashboard() -> str:
    """Admin dashboard with system statistics"""
    if current_user.email != 'admin@tau.edu.ng':  # Simple role check
        return "Unauthorized", 403
    
    hostels = Hostel.query.all()
    total_users = User.query.count()
    total_allocations = Allocations.query.count()
    
    admin_stats = {
        'total_hostels': len(hostels),
        'total_students': total_users,
        'total_allocations': total_allocations,
        'allocation_rate': f"{(total_allocations / total_users * 100) if total_users > 0 else 0:.1f}%"
    }
    
    return render_template('admin/admin_dashboard.html', stats=admin_stats, hostels=hostels)
