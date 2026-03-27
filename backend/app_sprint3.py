"""Sprint 3 version of the complete hospital system."""

from flask import Flask, render_template, request, redirect, url_for, session, flash, jsonify
import os
import sqlite3
from datetime import datetime, timedelta
import sys

# Add backend to path for imports
sys.path.insert(0, os.path.dirname(__file__))

# Import medical records blueprint
from medical_records import medical_records_bp

# Create Flask app for Sprint 3 (Complete System)
backend_dir = os.path.dirname(os.path.abspath(__file__))
template_folder = os.path.join(backend_dir, '..', 'frontend', 'templates')
static_folder = os.path.join(backend_dir, '..', 'frontend', 'static')

app = Flask(__name__,
            template_folder=template_folder,
            static_folder=static_folder)

app.config['SECRET_KEY'] = 'sprint3-complete-secret-key'
project_root = os.path.abspath(os.path.join(backend_dir, '..'))
app.config['DATABASE'] = os.path.join(project_root, 'data_store', 'hospital_sprint3.db')


def ensure_database_directory():
    """Create the configured database directory when needed."""
    database_dir = os.path.dirname(app.config['DATABASE'])
    if database_dir:
        os.makedirs(database_dir, exist_ok=True)

def get_db_connection():
    """Database connection helper"""
    conn = sqlite3.connect(app.config['DATABASE'])
    conn.row_factory = sqlite3.Row
    return conn

def init_db_sprint3():
    """Initialize complete Sprint 3 database"""
    ensure_database_directory()

    conn = get_db_connection()
    cursor = conn.cursor()

    # Users table
    cursor.execute('''CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL,
        role TEXT DEFAULT 'patient',
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )''')

    # Appointments table
    cursor.execute('''CREATE TABLE IF NOT EXISTS appointments (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        patient_id INTEGER,
        doctor_id INTEGER,
        appointment_date DATE,
        appointment_time TIME,
        status TEXT DEFAULT 'scheduled',
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (patient_id) REFERENCES users (id),
        FOREIGN KEY (doctor_id) REFERENCES users (id)
    )''')

    # Doctor availability table
    cursor.execute('''CREATE TABLE IF NOT EXISTS doctor_availability (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        doctor_id INTEGER,
        available_date DATE,
        start_time TIME,
        end_time TIME,
        is_recurring BOOLEAN DEFAULT 0
    )''')

    # Medical records table (new in Sprint 3)
    cursor.execute('''CREATE TABLE IF NOT EXISTS medical_records (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        patient_id INTEGER,
        doctor_id INTEGER,
        visit_date DATE,
        diagnosis TEXT,
        treatment TEXT,
        notes TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (patient_id) REFERENCES users (id),
        FOREIGN KEY (doctor_id) REFERENCES users (id)
    )''')

    conn.commit()
    conn.close()

def get_available_slots(doctor_id, date):
    """Get available time slots for a doctor on a given date"""
    # Default schedule: 9 AM to 5 PM, 30 min slots
    slots = []
    start = datetime.strptime('09:00', '%H:%M')
    end = datetime.strptime('17:00', '%H:%M')

    current = start
    while current < end:
        slots.append(current.strftime('%H:%M'))
        current += timedelta(minutes=30)

    # Remove booked slots
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT appointment_time FROM appointments WHERE doctor_id = ? AND appointment_date = ? AND status = "scheduled"',
                  (doctor_id, date))
    booked = cursor.fetchall()
    conn.close()

    booked_times = [row[0] for row in booked]
    available_slots = [slot for slot in slots if slot not in booked_times]

    return available_slots

# Register blueprint
app.register_blueprint(medical_records_bp)

# All Routes (Complete System)
@app.route('/')
def index():
    """Home page"""
    if 'user_id' in session:
        return redirect(url_for('dashboard'))
    return render_template('index.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    """User registration"""
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        retype_password = request.form.get('retype_password')

        if not username or not password or not retype_password:
            flash('All fields required.', 'error')
            return redirect(url_for('register'))

        if password != retype_password:
            flash('Passwords do not match.', 'error')
            return redirect(url_for('register'))

        try:
            conn = get_db_connection()
            cursor = conn.cursor()
            cursor.execute('INSERT INTO users (username, password, role) VALUES (?, ?, ?)',
                          (username, password, 'patient'))
            conn.commit()
            conn.close()

            flash('Registration successful! You can now login.', 'success')
            return redirect(url_for('login'))
        except sqlite3.IntegrityError:
            flash('Username already exists.', 'error')

    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    """User login"""
    if request.method == 'POST':
        identifier = request.form.get('identifier')
        password = request.form.get('password')

        if not identifier or not password:
            flash('All fields required.', 'error')
            return redirect(url_for('login'))

        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT id, username FROM users WHERE username = ? AND password = ?',
                      (identifier, password))
        user = cursor.fetchone()
        conn.close()

        if user:
            session['user_id'] = user[0]
            session['username'] = user[1]
            session['role'] = 'patient'
            return redirect(url_for('dashboard'))

        flash('Invalid credentials.', 'error')
        return redirect(url_for('login'))

    return render_template('login.html')

@app.route('/dashboard')
def dashboard():
    """Dashboard"""
    if 'user_id' not in session:
        return redirect(url_for('login'))

    # Mock upcoming appointments
    upcoming_appointments = [
        {'doctor': 'Dr. Smith', 'date': '2026-03-28', 'time': '10:00'},
        {'doctor': 'Dr. Johnson', 'date': '2026-04-01', 'time': '14:30'}
    ]

    return render_template('dashboard.html', upcoming_appointments=upcoming_appointments)

@app.route('/doctors')
def doctors():
    """Doctor listing"""
    if 'user_id' not in session:
        return redirect(url_for('login'))

    # Mock doctors data
    doctors_list = [
        {'id': 1, 'name': 'Dr. Smith', 'specialty': 'Cardiology', 'experience': '10 years'},
        {'id': 2, 'name': 'Dr. Johnson', 'specialty': 'Dermatology', 'experience': '8 years'},
        {'id': 3, 'name': 'Dr. Williams', 'specialty': 'Pediatrics', 'experience': '12 years'},
        {'id': 4, 'name': 'Dr. Brown', 'specialty': 'Orthopedics', 'experience': '15 years'}
    ]

    return render_template('doctors.html', doctors=doctors_list)

@app.route('/book', methods=['GET', 'POST'])
def book():
    """Appointment booking"""
    if 'user_id' not in session:
        return redirect(url_for('login'))
    if session.get('role') != 'patient':
        flash('Only patients can book appointments.', 'error')
        return redirect(url_for('dashboard'))

    if request.method == 'POST':
        step = request.form.get('step')
        if step == 'confirm':
            doctor_id = request.form.get('doctor_id')
            date = request.form.get('date')
            time = request.form.get('time')

            if not doctor_id or not date or not time:
                flash('All fields required.', 'error')
                return redirect(url_for('book'))

            # Check availability
            available = get_available_slots(int(doctor_id), date)
            if time not in available:
                flash('Time slot not available.', 'error')
                return redirect(url_for('book'))

            # Insert appointment
            conn = get_db_connection()
            cursor = conn.cursor()
            cursor.execute('INSERT INTO appointments (patient_id, doctor_id, appointment_date, appointment_time, status) VALUES (?, ?, ?, ?, ?)',
                          (session['user_id'], doctor_id, date, time, 'scheduled'))
            conn.commit()
            conn.close()

            flash('Appointment booked successfully.', 'success')
            return redirect(url_for('my_appointments'))

    # Mock doctors for selection
    doctors_list = [
        {'id': 1, 'name': 'Dr. Smith'},
        {'id': 2, 'name': 'Dr. Johnson'},
        {'id': 3, 'name': 'Dr. Williams'},
        {'id': 4, 'name': 'Dr. Brown'}
    ]

    today = datetime.now().strftime('%Y-%m-%d')
    return render_template('book.html', doctors=doctors_list, today=today)

@app.route('/my_appointments', methods=['GET', 'POST'])
def my_appointments():
    """View and manage appointments"""
    if 'user_id' not in session:
        return redirect(url_for('login'))

    if request.method == 'POST':
        appointment_id = request.form.get('appointment_id')
        if appointment_id:
            conn = get_db_connection()
            cursor = conn.cursor()
            cursor.execute('UPDATE appointments SET status = "cancelled" WHERE id = ? AND patient_id = ?',
                          (appointment_id, session['user_id']))
            conn.commit()
            conn.close()
            flash('Appointment cancelled.', 'info')
            return redirect(url_for('my_appointments'))

    # GET
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''SELECT a.id, a.appointment_date, a.appointment_time, a.status, u.username as doctor_name
                      FROM appointments a
                      JOIN users u ON a.doctor_id = u.id
                      WHERE a.patient_id = ? AND a.appointment_date >= date('now') AND a.status != 'completed'
                      ORDER BY a.appointment_date, a.appointment_time''', (session['user_id'],))
    appointments = cursor.fetchall()
    conn.close()

    return render_template('my_appointments.html', appointments=appointments)

@app.route('/api/available_slots')
def available_slots():
    """API endpoint for available time slots"""
    doctor_id = request.args.get('doctor_id')
    date = request.args.get('date')
    if not doctor_id or not date:
        return jsonify([])

    available = get_available_slots(int(doctor_id), date)
    return jsonify(available)

@app.route('/logout')
def logout():
    """Logout"""
    session.clear()
    return redirect(url_for('index'))

# Error handlers
@app.errorhandler(404)
def not_found(error):
    return render_template('404.html'), 404

@app.errorhandler(500)
def server_error(error):
    return render_template('500.html'), 500

if __name__ == '__main__':
    init_db_sprint3()
    print("🚀 Sprint 3 Server Running - Complete Hospital System")
    print("Features: Authentication + Booking + Medical Records + Testing")
    print("Access at: http://localhost:5003")
    print("Run tests with: python -m pytest tests/")
    app.run(host='0.0.0.0', port=5003, debug=True)
