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

The database was built using Python's sqlite3 library, which allows the 
script to access database functions throughout the program. A global 
DATABASE variable is used so the database can be called from any part 
of the system, ensuring patient and doctor data can be retrieved, 
written and deleted at any time. Sample users are loaded into the 
database on initialisation using parameterised SQL to prevent SQL 
injection attacks, with duplicate entries handled gracefully using 
exception handling to avoid crashes. The appointments table stores all 
booking data, allowing appointments to be created, viewed, rescheduled 
and deleted as required. The database is only initialised when directly 
called within the script, preventing unnecessary execution and 
improving overall system performance.

## What's Next?

Future sprints will add:
- Patient management
- Appointment scheduling
- Doctor profiles
- Dashboard

