# Sagun's Blog

A Django blog project.

## Requirements

- Python 3.11+ (works with your local environment)

## Setup (Windows)

```bat
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
```

## Environment variables

Copy `.env.example` to `.env` and set values, or set them in your shell.

Required for production:
- `DJANGO_SECRET_KEY`

Common:
- `DJANGO_DEBUG` (`1`/`0`)
- `DJANGO_ALLOWED_HOSTS` (comma-separated)

## Run

```bat
python manage.py migrate
python manage.py runserver
```

## Notes for GitHub

- Don’t commit your virtual environment (`env/`, `.venv/`), database (`db.sqlite3`), or uploads (`media/`).
- If you already committed them, remove from git tracking:

```bat
git rm -r --cached env media
git rm --cached db.sqlite3
```

Then commit the changes.
