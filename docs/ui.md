# TAU Hostel Management System - UI Documentation

## System Overview
This is a comprehensive User Interface system for the Thomas Adewumi University (TAU) Hostel Management System built with Flask, Bootstrap 5, and custom CSS.

## Project Structure

### Blueprints (Flask Application Routes)
```
blueprints/
├── auth.py              # User authentication (login, register, logout)
├── main.py              # Main routes (home, dashboard, admin, about, help)
├── hostels.py           # Hostel management routes
├── rooms.py             # Room management routes
├── allocations.py       # Room allocation routes
├── maintenance.py       # Maintenance reporting routes
└── feedback.py          # Feedback management routes
```

### HTML Templates
```
templates/
├── base.html            # Main template (navbar, footer, shared layout)
├── home.html            # Landing/home page
├── dashboard.html       # Student dashboard
├── about.html           # About page
├── help.html            # Help & FAQ page
├── login.html           # Login page
├── register.html        # Registration page
│
├── hostels/             # Hostel management templates
│   ├── list_hostels.html
│   ├── hostel_detail.html
│   ├── hostel_rooms.html
│   └── availability.html
│
├── rooms/               # Room management templates
│   ├── list_rooms.html
│   ├── room_detail.html
│   ├── bedspaces.html
│   └── room_stats.html
│
├── allocations/         # Allocation templates
│   ├── list_allocations.html
│   ├── my_allocation.html
│   ├── allocation_detail.html
│   ├── apply.html
│   └── hostel_allocations.html
│
├── maintenance/         # Maintenance templates
│   ├── list_maintenance.html
│   ├── my_reports.html
│   ├── report_issue.html
│   ├── report_detail.html
│   ├── hostel_maintenance.html
│   └── stats.html
│
├── feedback/            # Feedback templates
│   ├── list_feedback.html
│   ├── my_feedback.html
│   ├── feedback_detail.html
│   ├── submit_feedback.html
│   ├── hostel_feedback.html
│   └── stats.html
│
└── admin/               # Admin templates
    └── admin_dashboard.html
```

### CSS Styling
```
static/
└── css/
    └── custom.css       # Custom Bootstrap extensions and styling
```

## Key Features

### 1. Hostel Management
- **List Hostels**: View all available hostels with occupancy statistics
- **Hostel Details**: View detailed information about each hostel
- **Room Listing**: See all rooms in a hostel with availability status
- **Availability Stats**: Real-time occupancy and availability metrics

### 2. Room Management
- **Room Inventory**: Complete list of all rooms with capacity information
- **Room Details**: Detailed view of individual rooms
- **Bedspace Management**: View and manage individual bedspaces
- **Room Statistics**: Occupancy rates and statistics

### 3. Room Allocation
- **View Allocations**: See all allocations in the system
- **My Allocation**: View personal room allocation
- **Apply for Room**: Submit room allocation applications
- **Allocation History**: Track allocation transactions

### 4. Maintenance System
- **Report Issues**: Submit maintenance requests
- **Track Reports**: View status of reported issues
- **Maintenance Statistics**: System-wide maintenance metrics
- **Hostel Maintenance**: View maintenance reports by hostel

### 5. Feedback System
- **Submit Feedback**: Send feedback about hostel services
- **View Feedback**: See all feedback submissions
- **Feedback Statistics**: System-wide feedback metrics
- **Track Responses**: Monitor feedback responses from management

### 6. User Dashboard
- **Profile Management**: View and update user information
- **Quick Actions**: Fast access to common tasks
- **Status Overview**: Current allocation and room status
- **System Information**: Important notes and help links

### 7. Admin Dashboard
- **System Overview**: Key statistics and metrics
- **Hostel Management**: Manage all hostels
- **Allocation Tracking**: Monitor room allocations
- **Reports**: Access to maintenance and feedback reports

## Navigation Structure

### Top Navigation Bar
- Home (for logged-out users)
- Dashboard (for logged-in users)
- Hostels
- Rooms
- My Allocation
- Maintenance
- Feedback
- Help
- About
- Login/Register or Logout

## Database Integration

The UI seamlessly integrates with SQLAlchemy models:
- `Hostel`: Hostel information and statistics
- `Rooms`: Room details and occupancy
- `Bedspaces`: Individual bed management
- `Allocations`: Student allocations
- `Maintenance`: Maintenance requests
- `Feedback`: User feedback
- `User`: Student/user profiles

## URLs & Routes

```
/                           - Home page
/dashboard                  - User dashboard
/about                      - About page
/help                       - Help & FAQ
/admin                      - Admin dashboard

/auth/login                 - Login
/auth/register              - Registration
/auth/logout                - Logout

/hostels/                   - List hostels
/hostels/<id>               - Hostel details
/hostels/<id>/rooms         - Hostel rooms
/hostels/<id>/availability  - Hostel availability stats

/rooms/                     - List rooms
/rooms/<id>                 - Room details
/rooms/<id>/bedspaces       - Room bedspaces
/rooms/<id>/stats           - Room statistics

/allocations/               - List allocations
/allocations/my-allocation  - My allocation
/allocations/apply          - Apply for room
/allocations/<id>           - Allocation details
/allocations/hostel/<id>    - Hostel allocations

/maintenance/               - List maintenance
/maintenance/my-reports     - My reports
/maintenance/report         - Report issue
/maintenance/<id>           - Report details
/maintenance/stats          - Maintenance stats
/maintenance/hostel/<id>    - Hostel maintenance

/feedback/                  - List feedback
/feedback/my-feedback       - My feedback
/feedback/submit            - Submit feedback
/feedback/<id>              - Feedback details
/feedback/stats             - Feedback stats
/feedback/hostel/<id>       - Hostel feedback
```

## UI Components

### Cards
- Responsive card design with shadow and hover effects
- Color-coded borders for different sections
- Collapsible headers with icons

### Tables
- Responsive tables with hover effects
- Status badges with color coding
- Action buttons for quick operations

### Forms
- Bootstrap form controls
- Validation feedback
- Submit and cancel buttons

### Alerts
- Success, warning, danger, and info alerts
- Dismissible alerts with close buttons
- Status-specific styling

### Progress Bars
- Occupancy rate visualization
- Color-coded progress indicators
- Animated progress bars

### Badges
- Status indicators
- Color-coded by status
- Responsive sizing

## Styling Features

### Color Scheme
- Primary: #2c5aa0 (Blue)
- Success: #28a745 (Green)
- Warning: #ffc107 (Yellow)
- Danger: #dc3545 (Red)
- Info: #17a2b8 (Cyan)

### Responsive Design
- Mobile-first approach
- Breakpoints for tablets and desktops
- Flexible grid system
- Collapsible navigation

### Animations
- Smooth transitions
- Hover effects
- Transform animations
- Fade-in effects

## Browser Support
- Chrome 90+
- Firefox 88+
- Safari 14+
- Edge 90+
- Mobile browsers (iOS Safari, Chrome Mobile)

## Dependencies
- Flask: Web framework
- Bootstrap 5.3.3: CSS framework
- Bootstrap Icons 1.11.3: Icon library
- Flask-SQLAlchemy: ORM
- Flask-Login: User authentication

## Installation & Setup

1. Ensure all blueprints are registered in `app.py`
2. Create all template directories
3. Copy CSS file to static/css/ folder
4. Initialize database with `db.create_all()`
5. Run the Flask app with `python app.py`

## Usage Examples

### For Students:
1. Register an account
2. Login to access dashboard
3. Browse available hostels and rooms
4. Apply for room allocation
5. Track allocation status
6. Report maintenance issues
7. Submit feedback

### For Administrators:
1. Access admin dashboard at `/admin`
2. View system statistics
3. Manage hostels and allocations
4. Monitor maintenance reports
5. Review feedback submissions

## Future Enhancements
- Email notifications for status updates
- File upload for maintenance photos
- Advanced search and filtering
- Export functionality for reports
- Mobile app version
- Payment integration
- Room preferences matching algorithm
