# Electricity Usage Tracker

Django web app to record appliance usage and estimate the monthly electricity bill.

**Features:** register/login, per-user data, CRUD for appliances and usage logs,
slab-wise bill estimate, monthly usage chart.
**Tech:** Python, Django, SQLite, Bootstrap 5, Chart.js

## Run locally
    python -m venv venv
    venv\Scripts\activate        (Windows)   |   source venv/bin/activate (Mac/Linux)
    pip install -r requirements.txt
    python manage.py migrate
    python manage.py runserver
Open http://127.0.0.1:8000/ and register an account.

## How the bill is calculated
Units (kWh) = watts x hours / 1000. Slab rates are in `tracker/models.py` (`SLABS`).
