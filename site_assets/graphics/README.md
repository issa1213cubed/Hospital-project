# Graphics Folder

This folder contains all image assets for the Hospital System, including:

- **logo.png** - Hospital logo
- **doctor-icon.svg** - Doctor icon
- **patient-icon.svg** - Patient icon
- **background.jpg** - Background images
- **icons/** - Other UI icons used throughout the application

## Usage

Reference graphics in HTML using:
```html
<img src="{{ url_for('static', filename='graphics/logo.png') }}" alt="Hospital Logo">
```

Or in CSS:
```css
background-image: url('{{ url_for('static', filename='graphics/background.jpg') }}');
```
