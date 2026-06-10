# CodeAlpha Data Redundancy Removal

## Overview
This project is a Flask-based web application that collects contact records, normalizes submitted data, rejects duplicates, and stores only accepted entries in a SQLite database.

## Features
- Form for name, email, phone, and description
- Validation and sanitization for all fields
- Email normalization to lowercase
- Phone normalization by removing spaces and punctuation
- Duplicate detection by email and phone
- Possible-match detection using text similarity
- Accepted-record dashboard
- Record deletion support
- SQLite unique constraints for email and phone
- Professional responsive UI

## Technology Stack
- Python Flask
- SQLite
- HTML, CSS, Bootstrap
- Gunicorn for production

## Folder Structure
- app.py: Flask application and SQLite logic
- templates/index.html: Main page UI
- static/style.css: Styling
- tests/test_app.py: Validation and duplicate-detection tests

## Local Installation
```bash
cd CodeAlpha_DataRedundancyRemoval
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Local Run
```bash
python app.py
```
Open http://127.0.0.1:5000

## Testing
```bash
python -m unittest discover -s tests -v
```

## Render Deployment
1. Create a new Web Service on Render.
2. Connect this repository.
3. Use the following start command:
```bash
gunicorn app:app
```
4. Render will install requirements from requirements.txt automatically.

## Screenshots
- Capture the submission form with validation messages.
- Capture the accepted-record dashboard.
- Capture a duplicate rejection message.

## Future Improvements
- Add export to CSV
- Add pagination and search filters
- Add user authentication for admin actions

## Project Highlights
- Built a Flask application that accepts and validates structured contact submissions.
- Detects duplicates and possible near-duplicates using email, phone, and text similarity checks.
- Stores accepted records in SQLite and provides a simple dashboard for review.
- Includes automated tests covering validation, duplicate rejection, and similarity detection.

## GitHub Setup
```bash
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/your-username/CodeAlpha_DataRedundancyRemoval.git
git push -u origin main
```

## LinkedIn Demo Script
Record a short 30–60 second video showing:
1. A new submission being accepted.
2. A duplicate email being rejected.
3. The dashboard listing the accepted records.
