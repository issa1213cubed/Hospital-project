"""
Medical Records Portal - Sprint 3 Feature
Placeholder implementation for future medical records functionality
"""

from flask import Blueprint, render_template, session, redirect, url_for

# Create blueprint for medical records
medical_records_bp = Blueprint('medical_records', __name__,
                              template_folder='../frontend/templates',
                              static_folder='../frontend/static')

@medical_records_bp.route('/medical_records')
def medical_records():
    """Medical records portal - Sprint 3 feature"""
    if 'user_id' not in session:
        return redirect(url_for('login'))

    # Placeholder data for Sprint 3
    medical_records = [
        {
            'date': '2026-03-15',
            'doctor': 'Dr. Smith',
            'diagnosis': 'Routine checkup - All vitals normal',
            'treatment': 'Prescribed vitamins',
            'notes': 'Patient in good health'
        },
        {
            'date': '2026-02-20',
            'doctor': 'Dr. Johnson',
            'diagnosis': 'Seasonal allergies',
            'treatment': 'Antihistamine medication',
            'notes': 'Symptoms improved with treatment'
        }
    ]

    return render_template('medical_records.html', records=medical_records)