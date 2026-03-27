"""Feature coverage tests for booking and appointment flows."""

import os
import sqlite3
import sys
import tempfile

import pytest


sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'backend'))

from app import app, init_db  # noqa: E402


@pytest.fixture
def client():
    """Provide a Flask test client backed by a temporary database file."""
    fd, database_path = tempfile.mkstemp(suffix='.db')
    os.close(fd)

    app.config['TESTING'] = True
    app.config['DATABASE'] = database_path

    with app.test_client() as client:
        with app.app_context():
            init_db()
        yield client

    if os.path.exists(database_path):
        os.remove(database_path)


def register_and_login(client, username='testuser', password='testpass123'):
    """Create and authenticate a patient test user."""
    client.post(
        '/register',
        data={
            'username': username,
            'password': password,
            'retype_password': password,
        },
    )
    client.post(
        '/login',
        data={
            'identifier': username,
            'password': password,
        },
    )


def test_booking_flow(client):
    """Test appointment booking flow."""
    register_and_login(client)

    response = client.get('/book')
    assert response.status_code == 200
    assert b'Confirm Appointment' in response.data


def test_available_slots_api(client):
    """Test the available slots API returns JSON for a valid request."""
    register_and_login(client)

    response = client.get('/api/available_slots?doctor_id=1&date=2026-03-28')
    assert response.status_code == 200
    assert response.is_json
    assert '09:00' in response.get_json()


def test_cancel_appointment_flow(client):
    """Test cancelling an existing appointment."""
    register_and_login(client, username='cancel_user')

    conn = sqlite3.connect(app.config['DATABASE'])
    cursor = conn.cursor()
    cursor.execute('SELECT id FROM users WHERE username = ?', ('cancel_user',))
    patient_id = cursor.fetchone()[0]
    cursor.execute(
        'INSERT INTO users (username, email, password, role) VALUES (?, ?, ?, ?)',
        ('doctor_user', 'doctor_user@local.test', 'pass123', 'doctor'),
    )
    doctor_id = cursor.lastrowid
    cursor.execute(
        'INSERT INTO appointments (patient_id, doctor_id, appointment_date, appointment_time, status) VALUES (?, ?, ?, ?, ?)',
        (patient_id, doctor_id, '2099-01-01', '10:00', 'scheduled'),
    )
    appointment_id = cursor.lastrowid
    conn.commit()
    conn.close()

    response = client.post(
        '/my_appointments',
        data={'appointment_id': appointment_id},
        follow_redirects=True,
    )

    assert response.status_code == 200
    assert b'Appointment cancelled.' in response.data
