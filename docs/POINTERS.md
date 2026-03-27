# 🏥 Hospital System - Sprint 1 POINTERS

## Quick Start

```powershell
cd Hospital-project
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Visit: **http://127.0.0.1:5000**

## Sprint 1 Features

✅ User Registration  
✅ User Login  
✅ Calendar View (protected)  
✅ Logout  

## File Structure

```
app.py                      # Main app - contains all routes
page_templates/
  ├── base.html            # Base layout
  ├── index.html           # Home page
  ├── register.html        # Registration form
  ├── login.html           # Login form
  └── calendar.html        # Calendar view
site_assets/
  ├── styles/style.css     # All styles
  └── scripts/calendar.js  # Calendar generation
data_store/
  └── hospital.db          # SQLite (auto-created)
```

## Routes

| Route | Method | Purpose |
|-------|--------|---------|
| `/` | GET | Home page |
| `/register` | GET, POST | Register new user |
| `/login` | GET, POST | Login |
| `/calendar` | GET | Calendar (protected) |
| `/logout` | GET | Logout |
| (any other) | – | 404 with custom page depending on path |

## Database

Single `users` table:
- id
- username (unique)
- password
- created_at

## Key Code Locations

- **Routes**: app.py lines 35-90
- **Database init**: app.py lines 14-28
- **Calendar HTML**: page_templates/calendar.html
- **Calendar JS**: site_assets/scripts/calendar.js lines 3-40

## Common Tasks

### Test Registration
1. Go to http://127.0.0.1:5000
2. Click "Register"
3. Enter username & password
4. Log in with same credentials

### Debug in VS Code
1. Set breakpoints in `app.py`
2. Press F5 → Select "Flask: Hospital App"

### Add Route
1. Edit `app.py`
2. Add `@app.route('/path')` function

> Tip: use `@app.errorhandler` to catch 404/500 and render the custom templates in `page_templates/404.html` and `500.html`.
3. Create template in `page_templates/yourpage.html`

## Next Sprint

- Patient management
- Appointment creation
- Doctor profiles
- Dashboard with stats

