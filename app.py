"""Compatibility entrypoint for running the hospital app from the repo root."""

from backend.app import app, get_available_slots, init_db


if __name__ == '__main__':
    init_db()
    app.run(host='0.0.0.0', port=5000, debug=True)
