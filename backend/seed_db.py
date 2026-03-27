"""Seed the hospital database with sample data."""

import os
import sqlite3
from datetime import datetime, timedelta


PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
DATABASE = os.path.join(PROJECT_ROOT, 'data_store', 'hospital.db')


def seed_database():
    """Populate database with sample data."""
    os.makedirs(os.path.dirname(DATABASE), exist_ok=True)
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    sample_users = [
        ('admin', 'admin@example.com', 'admin123', 'admin'),
        ('dr_smith', 'dr.smith@example.com', 'pass123', 'doctor'),
        ('dr_johnson', 'dr.johnson@example.com', 'pass123', 'doctor'),
        ('nurse_emily', 'nurse.emily@example.com', 'pass123', 'nurse'),
        ('receptionist', 'receptionist@example.com', 'pass123', 'staff'),
    ]

    for username, email, password, role in sample_users:
        try:
            cursor.execute(
                'INSERT INTO users (username, email, password, role) VALUES (?, ?, ?, ?)',
                (username, email, password, role),
            )
        except sqlite3.IntegrityError:
            print(f"User {username} already exists")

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
            (name, dob, gender, contact, address),
        )

    today = datetime.now()
    sample_appointments = [
        (1, 2, today.strftime('%Y-%m-%d'), '10:00', 'scheduled'),
        (2, 3, (today + timedelta(days=1)).strftime('%Y-%m-%d'), '14:30', 'scheduled'),
        (3, 2, (today + timedelta(days=2)).strftime('%Y-%m-%d'), '09:00', 'scheduled'),
        (4, 3, (today + timedelta(days=3)).strftime('%Y-%m-%d'), '11:00', 'scheduled'),
    ]

    for patient_id, doctor_id, app_date, app_time, status in sample_appointments:
        cursor.execute(
            'INSERT INTO appointments (patient_id, doctor_id, appointment_date, appointment_time, status) VALUES (?, ?, ?, ?, ?)',
            (patient_id, doctor_id, app_date, app_time, status),
        )

    sample_staff = [
        (2, 'General Practitioner', 'General Medicine', '555-2001'),
        (3, 'Specialist', 'Cardiology', '555-2002'),
        (4, 'Registered Nurse', 'General', '555-2003'),
        (5, 'Receptionist', 'Administration', '555-2004'),
    ]

    for user_id, position, department, phone in sample_staff:
        cursor.execute(
            'INSERT INTO staff (user_id, position, department, phone) VALUES (?, ?, ?, ?)',
            (user_id, position, department, phone),
        )

    conn.commit()
    conn.close()
    print('Database seeded successfully.')


if __name__ == '__main__':
    seed_database()
