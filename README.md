# Patient-Centric Hospital Management System

A Flask-based hospital management system with patient registration, login, doctor browsing, appointment booking, appointment management, and a medical-records portal.

## Project Structure

```text
Hospital-project/
|-- app.py                  # Root entrypoint
|-- backend/                # Flask application code
|-- frontend/               # Templates and static assets
|-- data_store/             # SQLite database files
|-- tests/                  # Pytest suite
|-- docs/                   # Project documentation
`-- requirements.txt        # Python dependencies
```

## Local Setup

1. Create a virtual environment.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Run the app from the repository root:

```bash
python app.py
```

4. Open [http://localhost:5000](http://localhost:5000).

## Alternative Commands

Run the backend module directly:

```bash
python backend/app.py
```

Seed sample data:

```bash
python backend/seed_db.py
```

Run tests:

```bash
pytest tests
```

## Features

- User registration and login
- Doctor directory
- Multi-step appointment booking
- Appointment cancellation
- Medical records page
- Responsive HTML/CSS frontend

## Notes

- The app creates its SQLite database inside [data_store](C:/Users/kamar/Hospital-project/data_store).
- The main supported runtime entrypoint is [app.py](C:/Users/kamar/Hospital-project/app.py).
