import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from typing import Optional
from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from ..models import db, Allocations, User, Hostel, Rooms

allocations = Blueprint('allocations', __name__, url_prefix='/allocations')

@allocations.route('/')
def list_allocations() -> str:
    """List all allocations"""
    all_allocations = Allocations.query.all()
    return render_template('allocations/list_allocations.html', allocations=all_allocations)

@allocations.route('/my-allocation')
@login_required
def my_allocation() -> str:
    """View current user's allocation"""
    user_allocations = Allocations.query.filter_by(student_id=current_user.id).all()
    
    if not user_allocations:
        flash('You have no allocations yet', 'info')
        return render_template('allocations/my_allocation.html', allocation=None)
    
    allocation = user_allocations[0]  # Get the most recent allocation
    
    allocation_details = {
        'allocation': allocation,
        'room': allocation.room,
        'bedspace': allocation.bedspace,
        'hostel': allocation.hostel,
        'academic_info': f"{allocation.academic_year} - {allocation.semester}"
    }
    
    return render_template('allocations/my_allocation.html', **allocation_details)

@allocations.route('/hostel/<int:hostel_id>')
def hostel_allocations(hostel_id: int) -> str:
    """View all allocations for a specific hostel"""
    hostel = Hostel.query.get_or_404(hostel_id)
    hostel_allocs = Allocations.query.filter_by(hostel_id=hostel_id).all()
    
    return render_template('allocations/hostel_allocations.html',
                         hostel=hostel,
                         allocations=hostel_allocs,
                         total_allocations=len(hostel_allocs))

@allocations.route('/<int:allocation_id>')
def allocation_detail(allocation_id: int) -> str:
    """View detailed information about a specific allocation"""
    allocation = Allocations.query.get_or_404(allocation_id)
    
    return render_template('allocations/allocation_detail.html', allocation=allocation)

@allocations.route('/apply')
@login_required
def apply_allocation() -> str:
    """Apply for room allocation"""
    available_hostels = Hostel.query.all()
    return render_template('allocations/apply.html', hostels=available_hostels)

@allocations.route('/apply', methods=['POST'])
@login_required
def submit_allocation() -> str:
    """Submit room allocation application"""
    hostel_id = request.form.get('hostel_id')
    academic_year = request.form.get('academic_year')
    semester = request.form.get('semester')
    
    if not all([hostel_id, academic_year, semester]):
        flash('Please fill in all required fields', 'error')
        return redirect(url_for('allocations.apply_allocation'))
    
    flash('Allocation request submitted successfully!', 'success')
    return redirect(url_for('allocations.my_allocation'))
