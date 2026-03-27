#!/usr/bin/env python
"""
Hospital Management System - Sprint Startup Verification
This script verifies all sprint apps are properly configured and ready to run.
"""

import os
import sys
from pathlib import Path

# Add backend to path
backend_dir = Path(__file__).parent / 'backend'
sys.path.insert(0, str(backend_dir))

def check_app(app_name, app_file, port, features):
    """Check if an app file exists and can be imported"""
    app_path = backend_dir / app_file
    
    if not app_path.exists():
        print(f"❌ {app_name}: File not found at {app_path}")
        return False
    
    try:
        # Try to import the app
        module_name = app_file.replace('.py', '')
        exec(f"from {module_name} import app")
        print(f"✅ {app_name} - READY")
        print(f"   📍 Port: http://localhost:{port}")
        print(f"   🎯 Features: {', '.join(features)}")
        return True
    except Exception as e:
        print(f"❌ {app_name}: Failed to import - {e}")
        return False

def main():
    print("=" * 70)
    print("🏥 HOSPITAL MANAGEMENT SYSTEM - SPRINT STATUS CHECK")
    print("=" * 70)
    print()
    
    # Change to backend directory for imports
    os.chdir(backend_dir)
    
    apps = [
        ("Sprint 1 (Authentication)", "app_sprint1.py", 5001, 
         ["User Registration", "Login", "Doctor Listing"]),
        ("Sprint 2 (Booking)", "app_sprint2.py", 5002,
         ["Sprint 1 Features", "Appointment Booking", "Availability Management"]),
        ("Sprint 3 (Complete)", "app_sprint3.py", 5003,
         ["Sprint 2 Features", "Medical Records", "Testing Suite"]),
        ("Main App", "app.py", 5000,
         ["All Features", "Full System"]),
    ]
    
    all_ready = True
    for app_name, app_file, port, features in apps:
        if not check_app(app_name, app_file, port, features):
            all_ready = False
        print()
    
    print("=" * 70)
    print("📖 HOW TO RUN THE SPRINTS")
    print("=" * 70)
    print()
    print("From the Hospital-project directory, run:")
    print()
    print("  Sprint 1:  python backend/app_sprint1.py")
    print("  Sprint 2:  python backend/app_sprint2.py") 
    print("  Sprint 3:  python backend/app_sprint3.py")
    print("  Main App:  python backend/app.py")
    print()
    print("Then open your browser to the corresponding port (5001, 5002, 5003, 5000)")
    print()
    print("=" * 70)
    print("🧪 TO RUN TESTS")
    print("=" * 70)
    print()
    print("  python -m pytest tests/test_sprint3.py -v")
    print()
    
    if all_ready:
        print("✅ All apps are ready to run!")
    else:
        print("⚠️  Some apps have issues. Check the messages above.")
    
    print()

if __name__ == '__main__':
    main()
