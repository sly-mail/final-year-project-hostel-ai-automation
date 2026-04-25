import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from typing import Optional
from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required, current_user, LoginManager
from werkzeug.security import generate_password_hash, check_password_hash
from ..models import db, User

auth = Blueprint('auth', __name__)



@auth.route('/login', methods=['GET', 'POST'])
def login() -> str:
    if request.method == 'POST':
        email: str = request.form.get('email', '')
        password: str = request.form.get('password', '')
        remember: bool = bool(request.form.get('remember'))
        
        user: Optional[User] = User.query.filter_by(email=email).first()
        
        if user and check_password_hash(user.password, password):
            login_user(user, remember=remember)
            return redirect(url_for('main.dashboard'))
        else:
            flash('Invalid email or password', 'error')
    
    return render_template('login.html')

@auth.route('/register', methods=['GET', 'POST'])
def register() -> str:
    if request.method == 'POST':
        name: str = request.form.get('name', '')
        email: str = request.form.get('email', '')
        password: str = request.form.get('password', '')
        matric: str = request.form.get('matric', '')
        phone: str = request.form.get('phone', '')
        
        user_exists: Optional[User] = User.query.filter_by(email=email).first()
        if user_exists:
            flash('Email already registered', 'error')
            return render_template('register.html')
        
        hashed_password: str = generate_password_hash(password, method='pbkdf2:sha256')
        
        new_user = User(
            name=name,
            email=email,
            password=hashed_password,
            matric_number=matric,
            phone_number=phone
        )
        db.session.add(new_user)
        db.session.commit()
        flash('Registration successful! Please login.', 'success')
        return redirect(url_for('auth.login'))
    
    return render_template('register.html')

@auth.route('/logout')
@login_required
def logout() -> str:
    logout_user()
    return redirect(url_for('main.home'))
