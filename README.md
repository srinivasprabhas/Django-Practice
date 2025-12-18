# Django Practice Project

A Django web application for creating and managing blog posts with user authentication.

## Project Overview

This is a Django 6.0 project that implements a simple blog/post management system with user authentication. Users can register, login, and create posts with images. The project uses SQLite as the database and includes static files for styling and JavaScript functionality.

## Project Structure

```
Django Practice/
└── LESSONS/
    └── myproject/              # Main Django project directory
        ├── manage.py           # Django management script
        ├── db.sqlite3          # SQLite database file
        ├── media/              # User-uploaded media files (images)
        ├── static/             # Static files (CSS, JavaScript)
        │   ├── css/
        │   │   └── style.css
        │   └── js/
        │       └── main.js
        ├── templates/          # Base templates
        │   ├── layout.html    # Base template with navigation
        │   ├── Home.html       # Homepage template
        │   └── about.html     # About page template
        ├── myproject/          # Project settings and configuration
        │   ├── settings.py     # Django settings
        │   ├── urls.py         # Main URL configuration
        │   ├── views.py        # Main project views
        │   ├── wsgi.py         # WSGI configuration
        │   └── asgi.py         # ASGI configuration
        ├── posts/              # Posts application
        │   ├── models.py       # Post model (title, body, slug, date, banner)
        │   ├── views.py        # Post views (list, detail, create)
        │   ├── urls.py         # Post URL routing
        │   ├── admin.py        # Admin configuration
        │   └── templates/
        │       └── posts/
        │           ├── post_list.html
        │           ├── post_page.html
        │           └── post_new.html
        └── users/              # Users application
            ├── models.py       # User models (uses Django's built-in User)
            ├── views.py        # Authentication views (register, login, logout)
            ├── urls.py         # User URL routing
            └── templates/
                └── users/
                    ├── register.html
                    └── login.html
```

## Features

### Posts App
- **View Posts**: Browse all posts in reverse chronological order
- **Post Details**: View individual posts by slug
- **Create Posts**: Authenticated users can create new posts with:
  - Title (max 75 characters)
  - Body (text content)
  - Slug (URL-friendly identifier)
  - Banner image (optional, defaults to 'fallback.png')

### Users App
- **User Registration**: Create new user accounts
- **User Login**: Authenticate existing users
- **User Logout**: Sign out from the application
- **Protected Routes**: Post creation requires authentication

### Navigation
- Home page
- About page
- Posts list
- New post (authenticated users only)
- Register/Login (unauthenticated users)
- Logout (authenticated users)

## Prerequisites

Before running this project, ensure you have the following installed:

- **Python 3.8+** (Django 6.0 requires Python 3.10+)
- **pip** (Python package installer)
- **Virtual environment** (recommended)

## Installation & Setup

### 1. Navigate to the Project Directory

```bash
cd "C:\Users\p8900\Desktop\Django Practice\LESSONS\myproject"
```

### 2. Create a Virtual Environment (Recommended)

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### 3. Install Django

```bash
pip install django
```

Or if you have a `requirements.txt` file:

```bash
pip install -r requirements.txt
```

### 4. Run Database Migrations

```bash
# Create migration files (if needed)
python manage.py makemigrations

# Apply migrations to create database tables
python manage.py migrate
```

### 5. Create a Superuser (Optional - for Admin Access)

```bash
python manage.py createsuperuser
```

Follow the prompts to create an admin account. This allows you to access the Django admin panel at `/admin/`.

### 6. Run the Development Server

```bash
python manage.py runserver
```

The server will start at `http://127.0.0.1:8000/` by default.

## How to Run Django

### Starting the Development Server

```bash
python manage.py runserver
```

To run on a specific port:

```bash
python manage.py runserver 8080
```

To make the server accessible from other devices on your network:

```bash
python manage.py runserver 0.0.0.0:8000
```

### Stopping the Server

Press `Ctrl + C` in the terminal where the server is running.

## Managing Django

### Database Management

#### Create Migrations
When you modify models, create migration files:

```bash
python manage.py makemigrations
```

To create migrations for a specific app:

```bash
python manage.py makemigrations posts
python manage.py makemigrations users
```

#### Apply Migrations
Apply pending migrations to update the database:

```bash
python manage.py migrate
```

#### View Migration Status
Check which migrations have been applied:

```bash
python manage.py showmigrations
```

#### Rollback Migrations
To undo a migration:

```bash
python manage.py migrate posts 0001
```

### Django Admin Panel

Access the admin panel at `http://127.0.0.1:8000/admin/` after creating a superuser.

#### Register Models in Admin

Edit `posts/admin.py` or `users/admin.py` to register models:

```python
from django.contrib import admin
from .models import Post

admin.site.register(Post)
```

### Creating a Superuser

```bash
python manage.py createsuperuser
```

### Collecting Static Files (for Production)

```bash
python manage.py collectstatic
```

### Django Shell

Access the Django interactive shell:

```bash
python manage.py shell
```

Example usage in shell:

```python
from posts.models import Post
Post.objects.all()
Post.objects.create(title="Test", body="Content", slug="test")
```

### Running Tests

```bash
# Run all tests
python manage.py test

# Run tests for a specific app
python manage.py test posts
python manage.py test users
```

### Checking for Issues

```bash
# Check for common problems
python manage.py check

# Check for deployment issues
python manage.py check --deploy
```

## Common Django Commands

| Command | Description |
|---------|-------------|
| `python manage.py runserver` | Start the development server |
| `python manage.py makemigrations` | Create migration files for model changes |
| `python manage.py migrate` | Apply database migrations |
| `python manage.py createsuperuser` | Create an admin user |
| `python manage.py collectstatic` | Collect static files for production |
| `python manage.py shell` | Open Django interactive shell |
| `python manage.py test` | Run test suite |
| `python manage.py check` | Check for common problems |
| `python manage.py dbshell` | Open database shell |
| `python manage.py flush` | Clear all data from database |

## URL Routes

### Main Routes
- `/` - Homepage
- `/about/` - About page
- `/admin/` - Django admin panel

### Posts Routes
- `/posts/` - List all posts
- `/posts/new-post/` - Create new post (requires login)
- `/posts/<slug>/` - View individual post

### Users Routes
- `/users/register/` - User registration
- `/users/login/` - User login
- `/users/logout/` - User logout

## Development Notes

- **Database**: SQLite (default Django database)
- **Media Files**: Stored in `media/` directory
- **Static Files**: Stored in `static/` directory
- **Templates**: Uses Django template language with template inheritance
- **Authentication**: Uses Django's built-in authentication system

## Troubleshooting

### Port Already in Use
If port 8000 is already in use:

```bash
python manage.py runserver 8001
```

### Migration Issues
If you encounter migration errors:

```bash
# Delete migration files (except __init__.py) and db.sqlite3
# Then recreate:
python manage.py makemigrations
python manage.py migrate
```

### Static Files Not Loading
Ensure `DEBUG = True` in `settings.py` for development, or run:

```bash
python manage.py collectstatic
```

### Import Errors
Make sure you're in the correct directory and your virtual environment is activated.

## Security Notes

⚠️ **Important**: This project is configured for development only. Before deploying to production:

1. Set `DEBUG = False` in `settings.py`
2. Generate a new `SECRET_KEY`
3. Configure `ALLOWED_HOSTS`
4. Set up proper database (PostgreSQL, MySQL, etc.)
5. Configure static file serving
6. Set up HTTPS
7. Review Django's deployment checklist: https://docs.djangoproject.com/en/6.0/howto/deployment/checklist/

## Additional Resources

- [Django Documentation](https://docs.djangoproject.com/)
- [Django Tutorial](https://docs.djangoproject.com/en/6.0/intro/tutorial01/)
- [Django Best Practices](https://docs.djangoproject.com/en/6.0/misc/design-philosophies/)

## License

This is a practice project for learning Django.

