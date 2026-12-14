# Sagun's Blog

![Python](https://img.shields.io/badge/Python-3.12%2B-3776AB?logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-6.0-092E20?logo=django&logoColor=white)
![Bootstrap](https://img.shields.io/badge/Bootstrap-4-7952B3?logo=bootstrap&logoColor=white)
![SQLite](https://img.shields.io/badge/Database-SQLite-003B57?logo=sqlite&logoColor=white)
![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)
[![Live Demo](https://img.shields.io/badge/Live%20Demo-PythonAnywhere-2F9E44?logo=python&logoColor=white)](https://saaagun.pythonanywhere.com/)

A full-stack Django blog web application built by **Sagun Paudel**, featuring public article browsing, category filtering, keyword search, authenticated commenting, a custom management dashboard, and Django Admin integration.

**Live Site:** [saaagun.pythonanywhere.com](https://saaagun.pythonanywhere.com/)

---

## Features

### Public Blog
- **Home Page (`/`)**: Displays a hero banner for the latest featured post, followed by **Featured Posts** and **Recent Posts** sections (`status='published'`, ordered by `-updated_at`).
- **Category Browsing (`/category/<category_id>/`)**: Global navigation bar populated via context processor (`blogs.context_processors.get_categories`) and dedicated category listing pages.
- **Keyword Search (`/blogs/search/`)**: Searches published posts across `title`, `short_description`, and `blog_body`.
- **Single Post View (`/blogs/<slug>/`)**: Displays the full post, featured image, metadata, comment counter, and a comment form for authenticated users.
- **Dynamic Sidebar**: Renders an **About** section and active **Follow Us** social links ordered by `sort_order` and `name` from the `miscellaneous` app.

### User Authentication
- **Registration (`/register/`)**: Custom `RegistrationForm` (`username`, `email`, password).
- **Login (`/login/`) & Logout (`/logout/`)**: Uses Django's `AuthenticationForm` and session auth, redirecting signed-in users to `/dashboard/`.

### Custom Dashboard (`/dashboard/`)
- **Overview (`/dashboard/`)**: Protected by `@login_required`, displaying total category and post counts.
- **Posts CRUD (`/dashboard/posts/`)**: Create, edit, and delete blog posts with Pillow image uploads (`uploads/%Y/%m/%d/`), automatic slug generation (`<slugified-title>-<id>`), `draft`/`published` status, and `is_featured` toggle.
- **Categories CRUD (`/dashboard/categories/`)**: Create, update, and delete blog categories.
- **Users CRUD (`/dashboard/users/`)**: Create, edit, and delete users including `is_staff`, `is_active`, `is_superuser`, `groups`, and `user_permissions` (sidebar link gated by `perms.auth.view_user`).

### Django Admin (`/admin/`)
- **`BlogAdmin`**: Prepopulated `slug` from `title`, list display with status and timestamps, search by ID/title/category/status, and inline `is_featured` editing.
- **`CategoryAdmin` & `CommentAdmin`**: Standard management for categories and comments.
- **`AboutAdmin`**: Single-entry enforcement (`has_add_permission` allows adding only when no `About` record exists).
- **`SocialLinkAdmin`**: Inline editing for `sort_order` and `is_active`, plus search by name/URL.

---

## Tech Stack

- **Backend**: Python 3.12+ (developed with Python 3.14), Django `6.0.2`
- **Frontend**: Bootstrap 4, Font Awesome 4, Google Fonts (`Playfair Display`), `django-crispy-forms` (`2.5`), `crispy-bootstrap4` (`2025.6`), custom CSS (`blog_main/static/css/blog.css`)
- **Media Handling**: Pillow `12.1.0`
- **Database**: SQLite (`db.sqlite3`)

---

## Project Structure

```text
Blog/
├── blog_main/                  # Core Django project configuration, auth views, and static assets
│   ├── static/css/blog.css
│   ├── forms.py
│   ├── settings.py
│   ├── urls.py
│   └── views.py
├── blogs/                      # Categories, blog posts, comments, search, and context processor
│   ├── admin.py
│   ├── context_processors.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
├── Dashboard/                  # Custom dashboard for posts, categories, and users CRUD
│   ├── forms.py
│   ├── urls.py
│   └── views.py
├── miscellaneous/              # About section and ordered SocialLink models
│   ├── admin.py
│   └── models.py
├── templates/                  # Base, public blog, auth, 404, and dashboard HTML templates
│   └── dashboard/
├── manage.py
├── requirements.txt
├── LICENSE
└── README.md
```

---

## Key Routes

| Area | Route | Description |
| :--- | :--- | :--- |
| Public | `/` | Home page with hero featured post, featured & recent posts, and sidebar |
| Public | `/category/<int:category_id>/` | Published posts filtered by category |
| Public | `/blogs/search/` | Search published posts (`?keyword=...`) |
| Public | `/blogs/<slug:slug>/` | Single post detail view and comments |
| Auth | `/register/` | User registration page |
| Auth | `/login/` | User login page |
| Auth | `/logout/` | Log out and redirect to home |
| Dashboard | `/dashboard/` | Dashboard overview (login required) |
| Dashboard | `/dashboard/posts/` | Manage posts (`add/`, `edit/<id>/`, `delete/<id>/`) |
| Dashboard | `/dashboard/categories/` | Manage categories (`add/`, `edit/<id>/`, `delete/<id>/`) |
| Dashboard | `/dashboard/users/` | Manage users (`add/`, `edit/<id>/`, `delete/<id>/`) |
| Admin | `/admin/` | Django Admin interface |

---

## Getting Started

### Prerequisites
- Python 3.12+
- Git

### Installation & Local Setup

1. **Clone the repository**

   ```bash
   git clone https://github.com/Sagun4/Blog.git
   cd Blog
   ```

2. **Create and activate a virtual environment**

   - **Windows (PowerShell):**
     ```powershell
     python -m venv .venv
     .\.venv\Scripts\Activate.ps1
     ```
   - **Windows (Command Prompt):**
     ```bat
     python -m venv .venv
     .\.venv\Scripts\activate.bat
     ```
   - **macOS / Linux:**
     ```bash
     python3 -m venv .venv
     source .venv/bin/activate
     ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Apply database migrations**

   ```bash
   python manage.py migrate
   ```

5. **Create a superuser (optional, for `/admin/` and staff access)**

   ```bash
   python manage.py createsuperuser
   ```

6. **Run the development server**

   ```bash
   python manage.py runserver
   ```

   Open your browser at:
   - Blog Home: `http://127.0.0.1:8000/`
   - Custom Dashboard: `http://127.0.0.1:8000/dashboard/`
   - Django Admin: `http://127.0.0.1:8000/admin/`

---

## Production Notes

`blog_main/settings.py` is currently configured for local development (`DEBUG = True`, SQLite `db.sqlite3`, a development `SECRET_KEY`, and `ALLOWED_HOSTS = ['*']`). Before deploying to production:

- Move `SECRET_KEY` out of `blog_main/settings.py` into an environment variable.
- Set `DEBUG = False`.
- Restrict `ALLOWED_HOSTS` to your production domain(s).
- Run `python manage.py collectstatic` to collect static files into `STATIC_ROOT` (`staticfiles/`).
- Configure a production database (e.g., PostgreSQL) and dedicated static/media file hosting.

---

## License

This project is licensed under the [MIT License](LICENSE).
