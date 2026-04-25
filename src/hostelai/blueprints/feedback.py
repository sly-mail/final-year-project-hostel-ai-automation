import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from typing import Optional
from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from datetime import datetime
from ..models import db, Feedback, User, Hostel

feedback = Blueprint('feedback', __name__, url_prefix='/feedback')

@feedback.route('/')
def list_feedback() -> str:
    """List all feedback"""
    all_feedback = Feedback.query.all()
    return render_template('feedback/list_feedback.html', feedbacks=all_feedback)

@feedback.route('/my-feedback')
@login_required
def my_feedback() -> str:
    """View current user's feedback"""
    user_feedback = Feedback.query.filter_by(student_id=current_user.id).all()
    return render_template('feedback/my_feedback.html', feedbacks=user_feedback)

@feedback.route('/submit', methods=['GET', 'POST'])
@login_required
def submit_feedback() -> str:
    """Submit feedback"""
    if request.method == 'POST':
        hostel_id = request.form.get('hostel_id')
        feedback_text = request.form.get('feedback_text')
        
        if not feedback_text or not hostel_id:
            flash('Please fill in all required fields', 'error')
            return redirect(url_for('feedback.submit_feedback'))
        
        new_feedback = Feedback(
            student_id=current_user.id,
            hostel_id=hostel_id,
            feedback_text=feedback_text,
            feedback_date=datetime.now(),
            feedback_status='pending'
        )
        
        db.session.add(new_feedback)
        db.session.commit()
        
        flash('Feedback submitted successfully!', 'success')
        return redirect(url_for('feedback.my_feedback'))
    
    hostels = Hostel.query.all()
    return render_template('feedback/submit_feedback.html', hostels=hostels)

@feedback.route('/<int:feedback_id>')
def feedback_detail(feedback_id: int) -> str:
    """View detailed information about feedback"""
    fb = Feedback.query.get_or_404(feedback_id)
    
    return render_template('feedback/feedback_detail.html', feedback=fb)

@feedback.route('/hostel/<int:hostel_id>')
def hostel_feedback(hostel_id: int) -> str:
    """View all feedback for a specific hostel"""
    hostel = Hostel.query.get_or_404(hostel_id)
    hostel_feedback = Feedback.query.filter_by(hostel_id=hostel_id).all()
    
    status_count = {
        'pending': sum(1 for f in hostel_feedback if f.feedback_status == 'pending'),
        'reviewed': sum(1 for f in hostel_feedback if f.feedback_status == 'reviewed'),
        'addressed': sum(1 for f in hostel_feedback if f.feedback_status == 'addressed')
    }
    
    return render_template('feedback/hostel_feedback.html',
                         hostel=hostel,
                         feedbacks=hostel_feedback,
                         status_count=status_count)

@feedback.route('/stats')
def feedback_stats() -> str:
    """View feedback statistics"""
    all_feedback = Feedback.query.all()
    
    stats = {
        'total_feedback': len(all_feedback),
        'pending': sum(1 for f in all_feedback if f.feedback_status == 'pending'),
        'reviewed': sum(1 for f in all_feedback if f.feedback_status == 'reviewed'),
        'addressed': sum(1 for f in all_feedback if f.feedback_status == 'addressed')
    }
    
    return render_template('feedback/stats.html', stats=stats)
