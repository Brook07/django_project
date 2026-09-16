# Custom User and Signals Demo

This project implements the supplied PDF inside `django_listview_project`:

- Email-based `CustomUser` model using `AbstractUser`
- Custom user manager with `create_user` and `create_superuser`
- Admin registration for the custom user
- Authentication signals for login, logout, and failed login
- Model signals for save, delete, init, migrate, and related lifecycle events
- A custom `notification` signal and receiver

## Run

```bash
cd django_listview_project
source .venv/bin/activate
python manage.py makemigrations blog
python manage.py migrate
python manage.py runserver
```

Create an admin user with:

```bash
python manage.py createsuperuser
```

The admin page is available at `http://127.0.0.1:8000/admin/`. Signal output
is printed in the server terminal while users are created, authenticated, or
deleted.

## Test

```bash
python manage.py test
```