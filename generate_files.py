import os
import stat
import secrets
import platform
from pathlib import Path
import re

def generate_secret_key(length=50):
    """Generate a secure random secret key for Django settings."""
    chars = 'abcdefghijklmnopqrstuvwxyz0123456789!@#$%^&*(-_=+)'
    return ''.join(secrets.choice(chars) for _ in range(length))

def validate_name(name, type_name="name"):
    """Validate project or app name to ensure it is a valid Python identifier."""
    if not name:
        raise ValueError(f"{type_name} cannot be empty")
    if not re.match(r'^[a-zA-Z][a-zA-Z0-9_]*$', name):
        raise ValueError(f"{type_name} must start with a letter and contain only letters, numbers, or underscores")
    if name in {'migrations', 'static', 'templates'}:
        raise ValueError(f"{type_name} cannot be a reserved name like 'migrations', 'static', or 'templates'")
    return name

def make_executable(file_path):
    """Make a file executable on Unix-like systems."""
    if platform.system() != "Windows":
        try:
            st = os.stat(file_path)
            os.chmod(file_path, st.st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
        except OSError as e:
            print(f"Warning: Could not make {file_path} executable: {e}")

def create_project_files(project_dir, project_name, app_name):
    """Create Django project files (settings.py, urls.py, etc.)."""
    project_files = {
        '__init__.py': '',
        'asgi.py': f'''import os
from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', '{project_name}.settings')

application = get_asgi_application()
''',
        'wsgi.py': f'''import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', '{project_name}.settings')

application = get_wsgi_application()
''',
        'urls.py': f'''from django.urls import path, include

urlpatterns = [
    path('', include('{app_name}.urls')),
]
''',
        'settings.py': f'''import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = '{generate_secret_key()}'

DEBUG = True

ALLOWED_HOSTS = []

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    '{app_name}',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = '{project_name}.urls'

TEMPLATES = [
    {{
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {{
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        }},
    }},
]

WSGI_APPLICATION = '{project_name}.wsgi.application'

DATABASES = {{
    'default': {{
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }}
}}

AUTH_PASSWORD_VALIDATORS = [
    {{
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    }},
    {{
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    }},
    {{
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    }},
    {{
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    }},
]

LANGUAGE_CODE = 'en-us'

TIME_ZONE = 'UTC'

USE_I18N = True

USE_TZ = True

STATIC_URL = 'static/'

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
'''
    }

    for filename, content in project_files.items():
        file_path = project_dir / filename
        try:
            with file_path.open('w') as f:
                f.write(content)
        except OSError as e:
            raise OSError(f"Failed to write {file_path}: {e}")

def create_app_files(app_dir, app_name):
    """Create Django app files (models.py, views.py, etc.)."""
    app_files = {
        '__init__.py': '',
        'admin.py': '''from django.contrib import admin

# Register your models here.
''',
        'apps.py': f'''from django.apps import AppConfig

class {app_name.capitalize()}Config(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = '{app_name}'
''',
        'models.py': '''from django.db import models

# Create your models here.
''',
        'tests.py': '''from django.test import TestCase

# Create your tests here.
''',
        'views.py': '''from django.shortcuts import render

# Create your views here.
def index(request):
    return render(request, 'index.html')
''',
        'urls.py': f'''from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
]
''',
        'forms.py': '''from django import forms

# Create your forms here.
'''
    }

    for filename, content in app_files.items():
        file_path = app_dir / filename
        try:
            with file_path.open('w') as f:
                f.write(content)
        except OSError as e:
            raise OSError(f"Failed to write {file_path}: {e}")

def create_django_project(project_path, project_name, app_name):
    """
    Create a Django-like project structure with the specified project and app names.
    
    Args:
        project_path (str): Path where the project will be created
        project_name (str): Name of the Django project
        app_name (str): Name of the initial Django app
    """
    try:
        # Validate inputs
        project_path = Path(project_path).resolve()
        project_name = validate_name(project_name, "Project name")
        app_name = validate_name(app_name, "App name")

        # Create main project directory
        project_path.mkdir(parents=True, exist_ok=True)

        # Create manage.py
        manage_path = project_path / 'manage.py'
        with manage_path.open('w') as f:
            f.write(f'''#!/usr/bin/env python3
"""Django's command-line utility for administrative tasks."""
import os
import sys

def main():
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', '{project_name}.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    execute_from_command_line(sys.argv)

if __name__ == '__main__':
    main()
''')
        make_executable(manage_path)

        # Create project directory and files
        project_dir = project_path / project_name
        project_dir.mkdir(exist_ok=True)
        create_project_files(project_dir, project_name, app_name)

        # Create app directory and files
        app_dir = project_path / app_name
        app_dir.mkdir(exist_ok=True)

        # Create migrations directory
        (app_dir / 'migrations').mkdir(exist_ok=True)
        (app_dir / 'migrations' / '__init__.py').touch()

        # Create templates and static directories
        (app_dir / 'templates').mkdir(exist_ok=True)
        (app_dir / 'static').mkdir(exist_ok=True)

        # Create app files
        create_app_files(app_dir, app_name)

        # Create basic index.html template
        with (app_dir / 'templates' / 'index.html').open('w') as f:
            f.write(f'''<!DOCTYPE html>
<html>
<head>
    <title>{project_name} App</title>
</head>
<body>
    <h1>Welcome to {project_name}!</h1>
</body>
</html>
''')

        print(f"✅ Django-like structure created at: {project_path}")
        print("ℹ️ Next steps:")
        print(f"1. Create a virtual environment: `python -m venv venv`")
        print(f"2. Activate it: `source venv/bin/activate` (Unix) or `venv\\Scripts\\activate` (Windows)")
        print(f"3. Install Django: `pip install django`")
        print(f"4. Run migrations: `python manage.py migrate`")
        print(f"5. Start the server: `python manage.py runserver`")

    except ValueError as ve:
        print(f"❌ Error: {ve}")
    except PermissionError:
        print(f"❌ Error: Insufficient permissions to create files in {project_path}")
    except OSError as e:
        print(f"❌ Error: Failed to create project structure: {e}")
    except Exception as e:
        print(f"❌ Unexpected error: {str(e)}")

if __name__ == "__main__":
    project_path = "myproject"
    project_name = "myproject"
    app_name = "myapp"
    create_django_project(project_path, project_name, app_name)