# Hospital Management System - Sprint 2

**Current Sprint:** Registration, Login & Calendar View

## Setup

```powershell
# Create virtual environment
python -m venv venv

# Activate it
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the app
python app.py
```

Visit: `http://127.0.0.1:5000`

## Features

- ✅ User Registration
- ✅ User Login  
- ✅ Calendar View (protected)
- ✅ Logout

## Project Structure

```
Hospital-project/
├── app.py                    # Flask application
├── requirements.txt          # Dependencies
├── page_templates/           # HTML templates
│   ├── base.html
│   ├── index.html
│   ├── register.html
│   ├── login.html
│   └── calendar.html
└── site_assets/
    ├── styles/style.css
    └── scripts/calendar.js
```

## Database

SQLite database at `data_store/hospital.db` with `users` table only.

## What's Next?

Future sprints will add:
- Patient management
- Appointment scheduling
- Doctor profiles
- Dashboard

