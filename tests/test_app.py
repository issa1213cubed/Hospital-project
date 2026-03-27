"""Integration tests for the main hospital application."""

import os
import sys
import tempfile

import pytest


sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'backend'))

from app import app, get_available_slots, init_db  # noqa: E402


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


def test_home_page(client):
    """Test home page loads."""
    response = client.get('/')
    assert response.status_code == 200
    assert b'Hospital Management System' in response.data


def test_registration_page(client):
    """Test registration page loads."""
    response = client.get('/register')
    assert response.status_code == 200
    assert b'Registration' in response.data


def test_login_page(client):
    """Test login page loads."""
    response = client.get('/login')
    assert response.status_code == 200
    assert b'Login' in response.data


def test_doctors_page_requires_login(client):
    """Test doctors page requires authentication."""
    response = client.get('/doctors')
    assert response.status_code == 302
    assert '/login' in response.headers['Location']


def test_get_available_slots(client):
    """Test available slots function returns the expected slot window."""
    slots = get_available_slots(1, '2026-03-28')
    assert isinstance(slots, list)
    assert slots[0] == '09:00'
    assert slots[-1] == '16:30'
    assert len(slots) == 16


def test_user_registration_flow(client):
    """Test complete user registration flow."""
    response = client.post(
        '/register',
        data={
            'username': 'testuser',
            'password': 'testpass123',
            'retype_password': 'testpass123',
        },
        follow_redirects=True,
    )

    assert response.status_code == 200
    assert b'Login' in response.data


def test_user_login_flow(client):
    """Test user login flow."""
    client.post(
        '/register',
        data={
            'username': 'testuser',
            'password': 'testpass123',
            'retype_password': 'testpass123',
        },
    )

    response = client.post(
        '/login',
        data={
            'identifier': 'testuser',
            'password': 'testpass123',
        },
        follow_redirects=True,
    )

    assert response.status_code == 200
    assert b'Upcoming Appointments' in response.data


def test_user_can_view_medical_records_after_login(client):
    """Test medical records page is available from the main app."""
    client.post(
        '/register',
        data={
            'username': 'records_user',
            'password': 'testpass123',
            'retype_password': 'testpass123',
        },
    )
    client.post(
        '/login',
        data={
            'identifier': 'records_user',
            'password': 'testpass123',
        },
    )

    response = client.get('/medical_records')
    assert response.status_code == 200
    assert b'Medical Records' in response.data
