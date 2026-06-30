# Project Name

A high-performance, modular Python/Django project built with DRY and KISS architecture paradigms.

## 🚀 Capabilities & Features
- Core Engine: Initial setup phase.

## 🛠️ Quick Start & Setup
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py runserver
```

## 🔌 API & Usage Patterns
*(This section is updated dynamically by autonomous agents)*
- **No additional methods documented yet.**
# Django Freelance Developer Portfolio

A modern portfolio website built with Django, HTMX, Alpine.js, and Tailwind CSS.

## Setup Instructions

### 1. Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure Environment Variables

Copy `.env.example` to `.env` and update the values:

```bash
cp .env.example .env
```

Generate a new SECRET_KEY:

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

### 4. Run Migrations

```bash
python manage.py migrate
```

### 5. Create Superuser

```bash
python manage.py createsuperuser
```

### 6. Run Development Server

```bash
python manage.py runserver
```

Visit http://127.0.0.1:8000 to see your portfolio!

## Project Structure

```
.
├── config/              # Django project settings
├── portfolio/           # Portfolio app (projects, home)
├── blog/                # Blog app
├── contact/             # Contact form app
├── templates/           # Global templates
├── static/              # Static files (CSS, JS, images)
└── media/               # User-uploaded files
```

## Stack

- **Backend:** Django 4.2+
- **Frontend:** HTMX + Alpine.js + Tailwind CSS
- **Database:** PostgreSQL (production) / SQLite (development)
- **Deployment:** Fly.io / Railway

## Development Phases

See `PORTFOLIO_PLAN.md` for the complete 12-phase build plan.
