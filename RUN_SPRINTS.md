# How to Run the Hospital Management System Sprints

## Quick Start Guide

### Sprint 1: Authentication Only
```bash
python backend/app_sprint1.py
```
- **Port:** http://localhost:5001
- **Features:** User registration, login, doctor listing
- **Database:** `hospital_sprint1.db`

### Sprint 2: Booking System
```bash
python backend/app_sprint2.py
```
- **Port:** http://localhost:5002
- **Features:** Sprint 1 + appointment booking, availability management
- **Database:** `hospital_sprint2.db`

### Sprint 3: Complete System
```bash
python backend/app_sprint3.py
```
- **Port:** http://localhost:5003
- **Features:** Sprint 1 + Sprint 2 + medical records + testing
- **Database:** `hospital_sprint3.db`

### Main Complete App
```bash
python backend/app.py
```
- **Port:** http://localhost:5000
- **Features:** All features including medical records
- **Database:** `hospital.db`

## Run All Tests
```bash
python -m pytest tests/test_sprint3.py -v
```

## What Each Sprint Includes

| Feature | Sprint 1 | Sprint 2 | Sprint 3 | Main |
|---------|----------|----------|----------|------|
| Authentication | ✅ | ✅ | ✅ | ✅ |
| Doctor Listing | ✅ | ✅ | ✅ | ✅ |
| Booking System | ❌ | ✅ | ✅ | ✅ |
| Medical Records | ❌ | ❌ | ✅ | ✅ |
| Testing Suite | ❌ | ❌ | ✅ | ❌ |

## Default Login Credentials
After registration or using the system, you can:
1. Register a new account at `/register`
2. Login at `/login`
3. Browse doctors at `/doctors`
4. Book appointments at `/book` (Sprint 2+)
5. View medical records at `/medical_records` (Sprint 3)

## Troubleshooting

If you can't open a sprint:

1. **Check Python installation:**
   ```bash
   python --version
   ```

2. **Install Flask if needed:**
   ```bash
   pip install flask
   ```

3. **Make sure you're in the correct directory:**
   ```bash
   cd c:\Users\kamar\Hospital-project
   ```

4. **Run with verbose output to see any errors:**
   ```bash
   python backend/app_sprint1.py --debug
   ```

## Access the Apps
Once running, open your browser and go to:
- Sprint 1: `http://localhost:5001`
- Sprint 2: `http://localhost:5002`
- Sprint 3: `http://localhost:5003`
- Main app: `http://localhost:5000`
