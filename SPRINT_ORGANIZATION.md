# Sprint Code Organization Guide

This file documents which code belongs to each sprint for the Git branch reorganization.

## Sprint 1: Authentication & Doctor Listing
**Files to include:**
- Basic Flask app setup (app.py with minimal routes)
- User registration and login routes
- Doctor listing with mock data
- Basic database schema (users table only)
- Simple HTML templates (index, register, login, doctors)
- Basic CSS styling

**Routes in Sprint 1:**
- / (index)
- /register
- /login
- /logout
- /doctors (mock data only)

**Database tables in Sprint 1:**
- users

## Sprint 2: Appointment Booking System
**Additional files/features:**
- Appointment booking routes (/book)
- Calendar integration
- Time slot management
- Appointment management (/my_appointments)
- API routes (/api/available_slots)
- Enhanced database schema (appointments, doctor_availability)
- Multi-step booking JavaScript

**New routes in Sprint 2:**
- /book (GET/POST)
- /my_appointments (GET/POST)
- /api/available_slots

**New database tables in Sprint 2:**
- appointments
- doctor_availability

## Sprint 3: Medical Records & Polish
**Additional files/features:**
- Medical records portal (placeholder)
- UI/UX improvements
- Testing suite
- Performance optimizations
- Final documentation

**New routes in Sprint 3:**
- /medical_records (placeholder)

**Testing in Sprint 3:**
- Unit tests in tests/ directory
- Integration tests