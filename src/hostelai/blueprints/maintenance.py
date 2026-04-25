import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from typing import Optional
from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from datetime import datetime
from ..models import db, Maintenance, User, Hostel, Rooms

maintenance = Blueprint('maintenance', __name__, url_prefix='/maintenance')

@maintenance.route('/')
def list_maintenance() -> str:
    """List all maintenance reports"""
    all_maintenance = Maintenance.query.all()
    return render_template('maintenance/list_maintenance.html', reports=all_maintenance)

@maintenance.route('/my-reports')
@login_required
def my_reports() -> str:
    """View current user's maintenance reports"""
    user_reports = Maintenance.query.filter_by(student_id=current_user.id).all()
    return render_template('maintenance/my_reports.html', reports=user_reports)

@maintenance.route('/report', methods=['GET', 'POST'])
@login_required
def report_issue() -> str:
    """Report a maintenance issue"""
    if request.method == 'POST':
        room_id = request.form.get('room_id')
        issue_description = request.form.get('issue_description')
        
        if not issue_description or not room_id:
            flash('Please fill in all required fields', 'error')
            return redirect(url_for('maintenance.report_issue'))
        
        room = Rooms.query.get_or_404(room_id)
        
        new_report = Maintenance(
            room_id=room_id,
            issue_description=issue_description,
            reported_date=datetime.now(),
            status='pending',
            student_id=current_user.id,
            hostel_id=room.hostel_id,
            complaint_id=f"MAINT-{datetime.now().timestamp()}"
        )
        
        db.session.add(new_report)
        db.session.commit()
        
        flash('Maintenance issue reported successfully!', 'success')
        return redirect(url_for('maintenance.my_reports'))
    
    # Get user's room
    user_room = None
    if current_user.room_number:
        user_room = Rooms.query.filter_by(name=str(current_user.room_number)).first()
    
    return render_template('maintenance/report_issue.html', user_room=user_room)

@maintenance.route('/<int:report_id>')
def report_detail(report_id: int) -> str:
    """View detailed information about a maintenance report"""
    report = Maintenance.query.get_or_404(report_id)
    
    return render_template('maintenance/report_detail.html', report=report)

@maintenance.route('/hostel/<int:hostel_id>')
def hostel_maintenance(hostel_id: int) -> str:
    """View all maintenance reports for a specific hostel"""
    hostel = Hostel.query.get_or_404(hostel_id)
    reports = Maintenance.query.filter_by(hostel_id=hostel_id).all()
    
    status_count = {
        'pending': sum(1 for r in reports if r.status == 'pending'),
        'in_progress': sum(1 for r in reports if r.status == 'in progress'),
        'resolved': sum(1 for r in reports if r.status == 'resolved')
    }
    
    return render_template('maintenance/hostel_maintenance.html',
                         hostel=hostel,
                         reports=reports,
                         status_count=status_count)

@maintenance.route('/stats')
def maintenance_stats() -> str:
    """View maintenance statistics"""
    all_reports = Maintenance.query.all()
    
    stats = {
        'total_reports': len(all_reports),
        'pending': sum(1 for r in all_reports if r.status == 'pending'),
        'in_progress': sum(1 for r in all_reports if r.status == 'in progress'),
        'resolved': sum(1 for r in all_reports if r.status == 'resolved'),
        'resolution_rate': f"{(sum(1 for r in all_reports if r.status == 'resolved') / len(all_reports) * 100) if all_reports else 0:.1f}%"
    }
    
    return render_template('maintenance/stats.html', stats=stats)
