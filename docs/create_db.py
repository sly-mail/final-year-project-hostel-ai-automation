import os
import sys

# Add the project's root directory to the Python path
# This allows us to import the 'app' module from anywhere
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'venv', 'hostelai'))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

from app import create_app
from extensions import db

# Import all your models so SQLAlchemy knows about them
from models import User, Allocations, Hostel, Rooms, Roomtypes, Bedspaces, Maintenance, Feedback

app = create_app()

with app.app_context():
    # Drop all tables first to ensure a clean slate (optional, but good for a reset script)
    # db.drop_all()
    # print("Dropped all database tables.")

    # Create all tables based on models.py
    db.create_all()
    print("Database tables created successfully!")

    # --- Add Test Data from SETUP_GUIDE.md ---
    # Check if the test hostel already exists
    if not Hostel.query.filter_by(name='Boys Hostel A').first():
        print("Adding test hostel...")
        test_hostel = Hostel(
            name='Boys Hostel A',
            room_start=100,
            room_end=150,
            floors='5 floors',
            gender='male',
            campus='East Campus'
        )
        db.session.add(test_hostel)
        db.session.commit()
        print("Test hostel 'Boys Hostel A' added successfully.")
    else:
        print("Test hostel 'Boys Hostel A' already exists.")