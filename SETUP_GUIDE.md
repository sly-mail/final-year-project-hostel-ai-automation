# TAU Hostel Management System - Setup & Execution Guide

## Quick Start

### 1. Run the Application
```bash
cd "c:\Users\User\OneDrive\Desktop\Documents\final year project 2026\venv\hostelai"
python app.py
```

The application will start at `http://127.0.0.1:5000/`

### 2. Access the System

**Home Page**: `http://localhost:5000/`
- Landing page with system information
- Login and registration links

**After Login**:
- Navigate through the menu to access all modules
- Dashboard provides quick access to common tasks

## What Was Created

### ✅ Backend Blueprints (5 New)
- **hostels.py** - Hostel management and browsing
- **rooms.py** - Room listing and details
- **allocations.py** - Room allocation management
- **maintenance.py** - Issue reporting and tracking
- **feedback.py** - Feedback submission and management

### ✅ HTML Templates (30+ Pages)

**Hostel Module**:
- List all hostels with occupancy stats
- Hostel detail pages
- Room listing within hostel
- Availability statistics

**Rooms Module**:
- Complete room inventory
- Individual room details
- Bedspace management
- Room statistics and occupancy

**Allocations Module**:
- View all allocations
- Personal allocation dashboard
- Apply for new rooms
- Allocation transaction history

**Maintenance Module**:
- Report maintenance issues
- Track repair status
- View maintenance statistics
- System-wide maintenance overview

**Feedback Module**:
- Submit feedback about hostels
- Track feedback responses
- View feedback statistics
- Management response tracking

**Admin Module**:
- System overview dashboard
- Hostel management
- Statistics and metrics
- Quick access to all modules

### ✅ Static Files
- Enhanced CSS styling with Bootstrap extensions
- Responsive design for all devices
- Smooth animations and transitions

## Key Features

### 1. **Hostel Browser**
- View all hostels with real-time occupancy
- Detailed hostel information
- Room availability checker
- Statistics and metrics

### 2. **Room Management**
- Complete room inventory
- Bedspace allocation tracking
- Occupancy rate visualization
- Room statistics dashboard

### 3. **Allocation System**
- Apply for room allocation
- Track allocation status
- View allocation details
- Allocation history

### 4. **Maintenance Tracking**
- Submit maintenance reports
- Track issue status (Pending → In Progress → Resolved)
- View technician assignments
- System-wide maintenance statistics

### 5. **Feedback System**
- Submit hostel feedback
- Track feedback status
- View management responses
- Feedback statistics

### 6. **Admin Dashboard**
- System statistics and metrics
- Hostel management overview
- Allocation tracking
- Quick actions to all modules

## Navigation Menu

```
┌─ Home
├─ Dashboard (logged-in)
├─ Hostels
│   ├─ Browse all hostels
│   ├─ View hostel details
│   └─ Check availability
├─ Rooms
│   ├─ Room inventory
│   └─ Room details
├─ My Allocation
│   ├─ View your allocation
│   └─ Apply for room
├─ Maintenance
│   ├─ My reports
│   ├─ Report issue
│   └─ Maintenance stats
├─ Feedback
│   ├─ My feedback
│   ├─ Submit feedback
│   └─ Feedback stats
├─ Help
├─ About
└─ Account (Login/Register/Logout)
```

## Testing the System

### 1. Create Test Data
First, populate your database with sample data:
```python
from app import app, db
from models import Hostel, User, Rooms, Roomtypes

with app.app_context():
    db.create_all()
    
    # Add test hostel
    hostel = Hostel(
        name='Boys Hostel A',
        room_start=100,
        room_end=150,
        floors='5 floors',
        gender='male',
        campus='East Campus'
    )
    db.session.add(hostel)
    db.session.commit()
```

### 2. Test User Workflows
1. **Register** → `/auth/register`
2. **Login** → `/auth/login`
3. **Browse Hostels** → `/hostels/`
4. **View Rooms** → `/rooms/`
5. **Apply for Allocation** → `/allocations/apply`
6. **Report Issue** → `/maintenance/report`
7. **Submit Feedback** → `/feedback/submit`

## URL Reference

### Main Routes
```
GET  /                    - Home page
GET  /dashboard           - User dashboard
GET  /about               - About page
GET  /help                - Help & FAQ
GET  /admin               - Admin dashboard
```

### Hostel Routes
```
GET  /hostels/                      - List all hostels
GET  /hostels/<id>                  - Hostel details
GET  /hostels/<id>/rooms            - Rooms in hostel
GET  /hostels/<id>/availability     - Availability stats
```

### Room Routes
```
GET  /rooms/                        - List all rooms
GET  /rooms/<id>                    - Room details
GET  /rooms/<id>/bedspaces          - Bedspaces in room
GET  /rooms/<id>/stats              - Room statistics
```

### Allocation Routes
```
GET  /allocations/                  - List all allocations
GET  /allocations/my-allocation     - Your allocation
GET  /allocations/apply             - Apply for room
POST /allocations/apply             - Submit application
GET  /allocations/<id>              - Allocation details
GET  /allocations/hostel/<id>       - Hostel allocations
```

### Maintenance Routes
```
GET  /maintenance/                  - List all reports
GET  /maintenance/my-reports        - Your reports
GET  /maintenance/report            - Report form
POST /maintenance/report            - Submit report
GET  /maintenance/<id>              - Report details
GET  /maintenance/hostel/<id>       - Hostel maintenance
GET  /maintenance/stats             - Maintenance stats
```

### Feedback Routes
```
GET  /feedback/                     - List all feedback
GET  /feedback/my-feedback          - Your feedback
GET  /feedback/submit               - Feedback form
POST /feedback/submit               - Submit feedback
GET  /feedback/<id>                 - Feedback details
GET  /feedback/hostel/<id>          - Hostel feedback
GET  /feedback/stats                - Feedback stats
```

## UI Design Highlights

### 🎨 Visual Design
- Modern Bootstrap 5 framework
- Custom CSS with smooth animations
- Responsive grid layout
- Color-coded status indicators
- Professional card-based design

### 📊 Data Visualization
- Progress bars for occupancy rates
- Status badges (Pending, In Progress, Resolved)
- Tables with hover effects
- Statistics dashboards
- Occupancy charts

### 🎯 User Experience
- Intuitive navigation menu
- Quick action buttons
- Breadcrumb navigation
- Flash messages for feedback
- Form validation
- Loading states

### 📱 Responsive Design
- Mobile-first approach
- Collapsible navigation
- Flexible grids
- Touch-friendly buttons
- Optimized for all screen sizes

## Database Schema Integration

The UI works with these SQLAlchemy models:
- **Hostel**: Hostel information
- **User**: Student/user accounts
- **Rooms**: Room details
- **Roomtypes**: Room type definitions
- **Bedspaces**: Individual beds
- **Allocations**: Room allocations
- **Maintenance**: Maintenance requests
- **Feedback**: User feedback

## Troubleshooting

### Issue: Templates not found
**Solution**: Ensure template directories are created:
```bash
mkdir templates/hostels templates/rooms templates/allocations templates/maintenance templates/feedback templates/admin
```

### Issue: CSS not loading
**Solution**: Check that `static/css/custom.css` exists and file path is correct

### Issue: Blueprints not registered
**Solution**: Verify all blueprints are imported and registered in `app.py`:
```python
app.register_blueprint(hostels)
app.register_blueprint(rooms)
app.register_blueprint(allocations)
app.register_blueprint(maintenance)
app.register_blueprint(feedback)
```

### Issue: Database errors
**Solution**: Ensure you run `db.create_all()` in app context:
```python
with app.app_context():
    db.create_all()
```

## Performance Tips

1. **Lazy Loading**: Templates use lazy relationship loading
2. **Query Optimization**: Use `.first()` and `.all()` appropriately
3. **Caching**: Consider caching hostel and room lists
4. **Pagination**: For large datasets, implement pagination

## Security Notes

- All forms validate input on server side
- User authentication required for protected routes
- Password hashing with werkzeug.security
- CSRF protection enabled (add to forms if needed)
- SQL injection prevention via SQLAlchemy ORM

## Next Steps

1. ✅ Run the application
2. ✅ Create test data
3. ✅ Test user workflows
4. ✅ Customize colors and branding
5. ✅ Add more features as needed

## Support

For issues or questions about the UI system:
1. Check UI_DOCUMENTATION.md for detailed information
2. Review template files for specific functionality
3. Check Flask and Bootstrap documentation
4. Review model definitions in models.py

---

**Version**: 1.0  
**Last Updated**: 2026  
**Status**: Complete & Ready for Use
