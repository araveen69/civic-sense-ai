# CivicSense AI - Civic Issue Reporting System

An AI-powered platform that allows citizens to report civic issues 
(potholes, garbage, broken streetlights, etc.) via photo upload. The 
system automatically classifies the issue, estimates severity, detects
duplicate reports, assigns priority, and routes it to the correct 
municipal department.

## Features
- 📸 Image-based AI issue classification (10 categories)
- ⚡ Automated severity & priority scoring
- 🏛️ Auto-routing to relevant government department
- 🔁 Duplicate detection using geolocation
- 👍 Community upvoting to boost priority
- 💬 Citizen feedback form with an admin inbox
- 📊 Public dashboard with live charts
- 🔐 Admin panel for status management
- 📍 Tracking ID system for citizens

## Setup

```bash
pip install -r requirements.txt
python app.py
```

## Deploy on Render

The project pins Python 3.11 for compatibility with its current dependency versions.

1. Push this project to a GitHub repository.
2. In Render, choose **New +** → **Blueprint** and connect the repository. Render
   will read `render.yaml` and install the app.
3. When prompted, set `ADMIN_USERNAME` and a strong `ADMIN_PASSWORD`. Render
   generates `SECRET_KEY` automatically.
4. Deploy and open the public `onrender.com` URL shown on the service page.

The included configuration uses SQLite and stores uploaded images on the service's
local filesystem. Those files may be lost when a service is redeployed or its
instance is replaced. Set up persistent database and image storage before relying
on this deployment for real public submissions.