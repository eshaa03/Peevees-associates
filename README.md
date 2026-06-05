# Peevees Associates Demo

A Django-based construction and project management web application that supports user registration, worker management, project assignment, reporting, and feedback.

## Overview

This project is built with Django and includes a single app named `demoapp`. It provides:

- Constructor signup and login
- User registration and login
- Worker registration and login
- Project creation and assignment workflows
- Ongoing and completed project tracking
- Message and report management
- Feedback submission and listing

## Tech Stack

- Python
- Django 5.1.3
- SQLite3
- HTML templates
- Static assets (CSS, JavaScript, images)
- Media uploads for images and files

## Project Structure

- `manage.py` - Django management utility
- `demo/` - Django project settings and URL routing
- `demoapp/` - main application with models, views, templates, and static files
- `templates/` - HTML templates for pages and front-end UI
- `static/` - CSS, JS, fonts, and image assets
- `media/` - user-uploaded files and images
- `db.sqlite3` - SQLite database file

## Key URLs

The app declares the following routes in `demoapp/urls.py`:

- `/` — Home / landing page
- `/constructor/` — Constructor signup
- `/adminlogin/` — Admin login
- `/userreg/` — User registration
- `/userlogin/` — User login
- `/worker/` — Worker registration
- `/workerlogin/` — Worker login
- `/home/` — User dashboard
- `/workerhome/` — Worker dashboard
- `/add_product/`, `/add_project/`, `/add_ongoing_project/`, `/add_completed_work/` — Create content
- `/assign_workers/<project_id>/` — Assign a worker to a project
- `/send_message/<worker_id>/<project_id>/` — Send messages to workers
- `/feedback/` — Submit feedback
- `/report_list/` — View reports

## Installation

1. Create and activate a virtual environment:

```bash
python -m venv venv
venv\Scripts\activate
```

2. Install required packages:

```bash
pip install django==5.1.3 pillow
```

3. Apply database migrations:

```bash
python manage.py migrate
```

4. Run the development server:

```bash
python manage.py runserver
```

5. Open `http://127.0.0.1:8000/` in your browser.

## Notes

- The project stores images and uploaded files in the `media/` directory.
- Static files are served from the `static/` directory and configured in `demo/settings.py`.
- The current admin login is hard-coded in `demoapp/views.py`:
  - Email: `esha@gmail.com`
  - Password: `1234`

## Security

This project currently uses plaintext password fields and hard-coded credentials. Before using it in production, be sure to:

- Replace plaintext password management with Django's built-in authentication system
- Move sensitive configuration values to environment variables
- Remove the hard-coded `SECRET_KEY` and email credentials from `demo/settings.py`
- Use secure password hashing and validation

## Recommendations

- Add a `requirements.txt` file for dependency management.
- Implement Django admin or custom permission checks for admin-only actions.
- Store email credentials in environment variables and use `django-environ` or `python-decouple`.
- Add automated tests for registration, login, and project workflows.

