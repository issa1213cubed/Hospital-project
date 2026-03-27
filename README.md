# Hospital Management System 

# Sprint 1 - Authentication & Foundation 

Sprint 1 focused on laying the foundation of the system by building 
the core authentication process. The team developed a patient 
registration page with form validation, a secure login page with 
session management, and a doctor listing page populated with mock data. 
A basic navigation structure was set up to connect all pages together. 
The GitHub repository was also initialised during this sprint alongside 
a linked SQLite database containing patient and doctor information. 
Scrum roles were assigned with Hafzat as Scrum Master, Jade as Product 
Owner, and Issa and Joshua as the Development Team. Daily stand-ups 
were held to track progress and identify any blockers, with 
communication maintained through WhatsApp and GitHub collaboration.

# Sprint 2 - Registration, Login & Calendar View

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

