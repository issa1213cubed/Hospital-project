# Hospital Management System 
### Patient-Centric Hospital Self-Service System
**Module:** MCOMD2SWE Software Engineering  
**Team:** Hafzat Ebony-Oshodi, Issa Kamara, Jade Joubert, Joshua Clayton  
**Deadline:** 30th March 2026

## About The Project
A patient-centric hospital self-service system that allows patients to 
register, log in securely, view doctor availability, book appointments 
and access their own medical records. The system was built over three 
sprints using the Scrum agile methodology.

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
├── app.py                  # Flask application
├── seed_db.py              # Database seeder
├── requirements.txt        # Dependencies
├── config.py               # Configuration
├── page_templates/         # HTML templates
│   ├── base.html
│   ├── index.html
│   ├── register.html
│   ├── login.html
│   └── calendar.html
├── site_assets/
│   ├── styles/style.css
│   └── scripts/calendar.js
└── docs/                   # Supporting documentation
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

# Sprint 1 - Authentication & Foundation (Weeks 3-4)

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

# Sprint 2 - Booking System & Calendar (Weeks 5-6)

Sprint 2 focused on developing the core appointment booking system and 
real-time doctor availability calendar. The team built a booking 
interface that prevents double booking through a centralised locking 
system that updates in real time. Session management was hardened to 
prevent unauthorised access, with sessions expiring after a period of 
inactivity. A double booking vulnerability was identified and resolved 
during this sprint, ensuring that only one patient can occupy a time 
slot at any given time. The database was expanded to store appointment 
data, allowing bookings to be created, viewed, rescheduled and deleted. 
Testing coverage reached approximately 60-70% by the end of this sprint, 
with further testing planned for Sprint 3.

# Sprint 3 - Medical Records & Final UI (Weeks 7-8)

Sprint 3 focused on completing the medical records portal, finalising 
the user interface across all pages, and conducting end-to-end testing 
of the full system. Role-based access control was implemented to ensure 
patients can only view their own medical records and cannot access 
another patient's data. The full end-to-end user journey was tested 
including registration, login, appointment booking, viewing records and 
logout. All navigation links and buttons were verified to function 
correctly across every page. The doctor availability calendar was 
confirmed to update in real time when new appointments are booked. The 
team achieved the target of 90%+ test coverage by the end of this sprint.

# Project Summary

The completed system delivers all three core requirements set out in 
the project brief: a dynamic appointment booking interface, a secure 
personal portal for patients to view their own medical records, and a 
real-time calendar showing doctor availability for instant scheduling. 
The project was developed over six weeks across three two-week sprints 
using the Scrum agile methodology, with daily stand-ups, sprint 
planning, sprint reviews and retrospectives conducted throughout. 
Version control was maintained using this GitHub repository, with all 
team members contributing to the codebase collaboratively.

## Supporting Documentation
All wireframes, diagrams, burndown charts and persona profiles are 
available in the `/docs` folder of this repository.
