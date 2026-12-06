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

## Local image classification

Reports with **Let AI Decide** use the local, zero-shot CLIP image model
(`openai/clip-vit-base-patch32`). The model is downloaded and cached on the first
AI-classified report; set `CIVIC_CLIP_MODEL` to use another compatible CLIP model
ID or local model directory. Uploaded report images are processed locally and
are not sent to an inference API. Manual category selection does not require the
model. The model uses CPU inference and needs several hundred megabytes of disk
space and memory, so check the limits of your deployment host.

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
   generates `SECRET_KEY` automatically. Set `DATABASE_URL` to a PostgreSQL
   connection string from a persistent database provider such as
   [Neon](https://neon.tech/). Use its pooled connection string and keep the
   connection string private.
4. Deploy and open the public `onrender.com` URL shown on the service page.

In Render, set `DATABASE_URL` under the service's **Environment** settings, then
choose **Manual Deploy** → **Deploy latest commit**. The app requires this variable
in production rather than silently falling back to temporary SQLite storage.
Existing reports in the old SQLite database are not automatically copied to the
new database. Uploaded images still use the service's local filesystem and need
separate persistent object storage.