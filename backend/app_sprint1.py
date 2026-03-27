"""
Sprint 1 Version: Authentication and Doctor Listing
This is the minimal version showing only Sprint 1 features
"""

from flask import Flask, render_template, request, redirect, url_for, session, flash
import os
import sqlite3

# Create Flask app for Sprint 1
backend_dir = os.path.dirname(os.path.abspath(__file__))
template_folder = os.path.join(backend_dir, '..', 'frontend', 'templates')
static_folder = os.path.join(backend_dir, '..', 'frontend', 'static')

app = Flask(__name__,
            template_folder=template_folder,
            static_folder=static_folder)

app.config['SECRET_KEY'] = 'sprint1-secret-key'
app.config['DATABASE'] = os.path.join(os.path.dirname(__file__), 'data_store', 'hospital_sprint1.db')

def get_db_connection():
    """Database connection helper"""
    conn = sqlite3.connect(app.config['DATABASE'])
    conn.row_factory = sqlite3.Row
    return conn

def init_db_sprint1():
    """Initialize Sprint 1 database (users table only)"""
    if not os.path.exists('data_store'):
        os.makedirs('data_store')

    conn = get_db_connection()
    cursor = conn.cursor()

    # Users table only for Sprint 1
    cursor.execute('''CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL,
        role TEXT DEFAULT 'patient',
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )''')

    conn.commit()
    conn.close()

# Sprint 1 Routes Only
@app.route('/')
def index():
    """Home page - redirects to login if not authenticated"""
    if 'user_id' in session:
        return redirect(url_for('dashboard'))
    return render_template('index.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    """User registration - Sprint 1 feature"""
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
    """User login - Sprint 1 feature"""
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
    """Dashboard - Sprint 1 feature"""
    if 'user_id' not in session:
        return redirect(url_for('login'))

    # Mock data for Sprint 1
    upcoming_appointments = []
    return render_template('dashboard.html', upcoming_appointments=upcoming_appointments)

@app.route('/doctors')
def doctors():
    """Doctor listing - Sprint 1 feature"""
    if 'user_id' not in session:
        return redirect(url_for('login'))

    # Mock doctors data for Sprint 1
    doctors_list = [
        {'id': 1, 'name': 'Dr. Smith', 'specialty': 'Cardiology', 'experience': '10 years'},
        {'id': 2, 'name': 'Dr. Johnson', 'specialty': 'Dermatology', 'experience': '8 years'},
        {'id': 3, 'name': 'Dr. Williams', 'specialty': 'Pediatrics', 'experience': '12 years'},
        {'id': 4, 'name': 'Dr. Brown', 'specialty': 'Orthopedics', 'experience': '15 years'}
    ]

    return render_template('doctors.html', doctors=doctors_list)

@app.route('/logout')
def logout():
    """Logout - Sprint 1 feature"""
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
    init_db_sprint1()
    print("🚀 Sprint 1 Server Running - Authentication & Doctor Listing Only")
    print("Features: Registration, Login, Doctor Listing (Mock Data)")
    print("Missing: Appointment Booking, Medical Records")
    app.run(host='0.0.0.0', port=5001, debug=True)