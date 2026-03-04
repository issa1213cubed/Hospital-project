"""
Database seed script - Initializes the database with sample data
Run this ONLY if you want to populate the database with test data
"""

import sqlite3
from datetime import datetime, timedelta

DATABASE = 'data_store/hospital.db'

def seed_database():
    """Populate database with sample data."""
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    
    # Insert sample users
    sample_users = [
        ('admin', 'admin123', 'admin'),
        ('dr_smith', 'pass123', 'doctor'),
        ('dr_johnson', 'pass123', 'doctor'),
        ('nurse_emily', 'pass123', 'nurse'),
        ('receptionist', 'pass123', 'staff'),
    ]
    
    for username, password, role in sample_users:
        try:
            cursor.execute(
                'INSERT INTO users (username, password, role) VALUES (?, ?, ?)',
                (username, password, role)
            )
        except sqlite3.IntegrityError:
            print(f"User {username} already exists")
    
    # Insert sample patients
    sample_patients = [
        ('John Doe', '1985-05-15', 'Male', '555-0101', '123 Main St'),
        ('Jane Smith', '1990-03-22', 'Female', '555-0102', '456 Oak Ave'),
        ('Robert Brown', '1978-07-10', 'Male', '555-0103', '789 Pine Rd'),
        ('Maria Garcia', '1992-11-05', 'Female', '555-0104', '321 Elm St'),
        ('James Wilson', '1988-01-18', 'Male', '555-0105', '654 Maple Dr'),
    ]
    
    for name, dob, gender, contact, address in sample_patients:
        cursor.execute(
            'INSERT INTO patients (name, date_of_birth, gender, contact, address) VALUES (?, ?, ?, ?, ?)',
            (name, dob, gender, contact, address)
        )
    
    # Insert sample appointments
    today = datetime.now()
    sample_appointments = [
        (1, 2, today.strftime('%Y-%m-%d'), '10:00', 'Regular checkup', 'scheduled'),
        (2, 3, (today + timedelta(days=1)).strftime('%Y-%m-%d'), '14:30', 'Follow-up visit', 'scheduled'),
        (3, 2, (today + timedelta(days=2)).strftime('%Y-%m-%d'), '09:00', 'Lab work', 'scheduled'),
        (4, 3, (today + timedelta(days=3)).strftime('%Y-%m-%d'), '11:00', 'Consultation', 'scheduled'),
    ]
    
    for patient_id, doctor_id, app_date, app_time, reason, status in sample_appointments:
        cursor.execute(
            'INSERT INTO appointments (patient_id, doctor_id, appointment_date, appointment_time, reason, status) VALUES (?, ?, ?, ?, ?, ?)',
            (patient_id, doctor_id, app_date, app_time, reason, status)
        )
    
    # Insert sample staff
    sample_staff = [
        (2, 'General Practitioner', 'General Medicine', '555-2001'),
        (3, 'Specialist', 'Cardiology', '555-2002'),
        (4, 'Registered Nurse', 'General', '555-2003'),
        (5, 'Receptionist', 'Administration', '555-2004'),
    ]
    
    for user_id, position, department, phone in sample_staff:
        cursor.execute(
            'INSERT INTO staff (user_id, position, department, phone) VALUES (?, ?, ?, ?)',
            (user_id, position, department, phone)
        )
    
    conn.commit()
    conn.close()
    print("✓ Database seeded successfully!")

if __name__ == '__main__':
    seed_database()
