# TodoWoo

**TodoWoo** is a sleek and intuitive task management web application built with Django and Bootstrap 5. It allows users to create, manage and track tasks with a clean, modern interface. Features include user authentication, task prioritization, and completion tracking, all wrapped in a visually appealing design with teal and orange accents.

![TodoWoo Screenshot](images/image.png) <!-- Replace with actual screenshot -->

## Features
- **User Authentication**: Secure signup, login, and logout functionality.
- **Task Management**:
  - Create, edit, and delete tasks.
  - Mark tasks as important for prioritization.
  - View active and completed tasks separately.
- **Responsive Design**: Built with Bootstrap 5 and custom CSS for a modern, mobile-friendly UI.
- **Interactive UI**: Smooth animations, hover effects, and a clean layout with Poppins font.
- **Secure**: CSRF protection and user-specific task access.

## Tech Stack
- **Backend**: Django (Python)
- **Frontend**: Bootstrap 5, jQuery, HTML/CSS, Google Fonts (Poppins)
- **Database**: SQLite (default, configurable for PostgreSQL or others)
- **Static Files**: Django static files for logo and custom assets

## Prerequisites
- Python 3.8+
- pip (Python package manager)
- Virtualenv (recommended)
- Git

## Installation
1. **Clone the Repository**:
   ```
   git clone https://github.com/yourusername/TodoWoo.git
   cd todowoo
   ```
2. **Set Up Virtual Environment:**
```
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```
3. **Install Dependencies:**
```
pip install -r requirements.txt
```
4. **Apply Migrations:**
```
python manage.py makemigrations
python manage.py migrate
```
5. **Create Superuser (Optional):**
```
python manage.py createsuperuser
```
6. **Collect Static Files:**
```
python manage.py collectstatic
```
7. **Run the Development Server:**
```
python manage.py runserver
```

## Usage
- Sign Up/Login: Create an account or log in to access task management features.
- Create Tasks: Use the "Create" page to add new tasks with titles, notes, and an "Important" flag.
- Manage Tasks:
    - View active tasks on the "Current" page.
    - Mark tasks as complete or delete them from the task view.
    - Check completed tasks on the "Completed" page.

- Logout: Securely log out from the navbar.


## Project Structure
```
myproject/                 <-- main project path
├── manage.py
├── myproject/             <-- Django project folder
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── myapp/                 <-- Django app folder
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── forms.py
│   ├── tests.py
│   ├── templates/
│   │   └── index.html
│   ├── static/
│   └── migrations/
│       └── __init__.py
```
