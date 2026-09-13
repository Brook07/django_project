# Django Authentication Project

This project is a small Django website that demonstrates user registration,
login, logout, and a protected dashboard.

The project uses Django's built-in `User` model. It does not create a custom
user model or a custom database model.

## What This Project Can Do

- Show a home page.
- Create a new user account.
- Check a username and password during login.
- Keep a logged-in user signed in with a Django session.
- Show a dashboard only to logged-in users.
- Log a user out.
- Open the Django admin site.

## Project Structure

```text
authentication_/
|
|-- manage.py
|-- db.sqlite3
|-- README.md
|-- superuser.md
|
|-- authentication_/          # Django project configuration package
|   |-- __init__.py
|   |-- settings.py
|   |-- urls.py
|   |-- asgi.py
|   `-- wsgi.py
|
`-- accounts/                 # Application containing authentication features
    |-- __init__.py
    |-- admin.py
    |-- apps.py
    |-- forms.py
    |-- models.py
    |-- tests.py
    |-- urls.py
    |-- views.py
    |-- migrations/
    `-- templates/accounts/
        |-- home.html
        |-- login.html
        |-- register.html
        |-- dashboard.html
        `-- profile.html
```

## Django Terminology

Before reading the files, these words are useful:

- **Project**: The complete Django website configuration. Here it is the
  `authentication_` package.
- **App**: A feature area inside a project. Here `accounts` contains the
  authentication code.
- **URL pattern**: A rule that connects a browser URL to Python code.
- **View**: Python code that receives a request and returns a response.
- **Template**: An HTML file that Django fills with data.
- **Form**: Code that displays fields and validates submitted data.
- **Session**: Server-side information that remembers the logged-in user
  between requests.
- **Migration**: A description of database changes.

## How to Run the Project

Run these commands from the directory that contains `manage.py`:

```bash
cd /home/utsav/Documents/django_project/authentication_
source /home/utsav/Documents/django_project/.venv/bin/activate
python manage.py migrate
python manage.py runserver
```

Open this address in a browser:

```text
http://127.0.0.1:8000/
```

To stop the development server, press `Ctrl+C` in the terminal.

If Django is not installed in the active environment, install it with:

```bash
python -m pip install django
```

## Start Here: `manage.py`

`manage.py` is the command-line entry point for this Django project.

When a command such as `python manage.py runserver` is executed:

1. Python starts `manage.py`.
2. `DJANGO_SETTINGS_MODULE` is set to `authentication_.settings`.
3. Django loads the settings from `authentication_/settings.py`.
4. Django runs the requested command.

The same file is used for commands such as:

```bash
python manage.py check
python manage.py migrate
python manage.py createsuperuser
python manage.py test
```

## Project Configuration: `authentication_/settings.py`

This file controls the whole Django project.

### `BASE_DIR`

`BASE_DIR` points to the folder containing `manage.py`. It is used to create
the path to the SQLite database.

### `SECRET_KEY`

Django uses this value for security-related signing, including sessions.
It must be kept private and changed for a real production deployment.

### `DEBUG`

`DEBUG = True` gives detailed error pages during development. It must be set
to `False` in production.

### `ALLOWED_HOSTS`

This list contains the host names that may serve the site. It is empty for
the current local development setup.

### `INSTALLED_APPS`

This list enables Django features and the local app:

- `django.contrib.admin`: Admin site.
- `django.contrib.auth`: Users, passwords, authentication, and permissions.
- `django.contrib.contenttypes`: Records model types used by Django.
- `django.contrib.sessions`: Stores session data for logged-in users.
- `django.contrib.messages`: Temporary messages between requests.
- `django.contrib.staticfiles`: Static file support.
- `authentication_`: Listed by this project, although the main feature code is
  in `accounts`.
- `accounts`: The local authentication application.

### `MIDDLEWARE`

Middleware runs around requests and responses. In this project it provides:

- Security headers and protections.
- Session support.
- Common request and response behavior.
- CSRF protection for submitted forms.
- Authentication information on `request.user`.
- Temporary messages.
- Clickjacking protection.

The authentication middleware is why views and templates can use
`request.user`, `user.is_authenticated`, and `user.username`.

### `ROOT_URLCONF`

```python
ROOT_URLCONF = 'authentication_.urls'
```

This tells Django to begin URL matching in `authentication_/urls.py`.

### `TEMPLATES`

`APP_DIRS = True` tells Django to search inside installed apps for templates.
That is why these files are found in `accounts/templates/accounts/`.

The authentication context processor makes the current user available in
templates as `user`.

### `DATABASES`

The project uses SQLite:

```text
db.sqlite3
```

This database stores Django users, sessions, permissions, and other built-in
data. The project does not define any model in `accounts/models.py`.

### Password validation

Django checks new passwords for:

- Similarity to user information.
- Minimum length.
- Common passwords.
- Passwords made only from numbers.

### Authentication redirect settings

```python
LOGIN_URL = "/login/"
LOGIN_REDIRECT_URL = "/dashboard/"
LOGOUT_REDIRECT_URL = "/login/"
```

These settings define where Django sends users when authentication is needed,
after login, and after logout.

## Root URL Configuration: `authentication_/urls.py`

This is the first URL file Django checks.

| URL pattern | Code used | Purpose |
| --- | --- | --- |
| `/admin/` | `admin.site.urls` | Django administration site |
| `/` | `accounts.views.home` | Home page |
| Other account URLs | `include('accounts.urls')` | Sends matching URLs to the accounts app |

The empty path `''` is used twice intentionally here: one entry handles the
home page and the other includes the account URL patterns.

## The Accounts App

### `accounts/apps.py`

Defines the app configuration class `AccountsConfig`. The `name` value tells
Django that the app package is named `accounts`.

### `accounts/urls.py`

This file contains the authentication URL patterns:

| URL | View | Name |
| --- | --- | --- |
| `/login/` | `login_view` | `login` |
| `/register/` | `register_view` | `register` |
| `/logout/` | `logout_view` | `logout` |
| `/dashboard/` | `dashboard` | `dashboard` |

The names are used by templates with tags such as
`{% url 'dashboard' %}`. Using names avoids hard-coding links throughout the
HTML.

### `accounts/views.py`

Views contain the main application behavior.

#### `home(request)`

Renders `accounts/home.html`. The template displays different links depending
on whether `request.user` is authenticated.

#### `login_view(request)`

For a `GET` request, it displays the login page.

For a `POST` request, it:

1. Reads `username` and `password` from the submitted form.
2. Calls Django's `authenticate()` function.
3. If the credentials are correct, calls `login()`.
4. Redirects the user to the dashboard.
5. If the credentials are incorrect, renders the login page with an error.

`authenticate()` checks the password safely against Django's stored password
hash. The plain password is not stored in the database.

#### `register_view(request)`

For a `GET` request, it creates an empty `UserRegisterForm` and displays it.

For a `POST` request, it:

1. Places the submitted data into `UserRegisterForm`.
2. Calls `form.is_valid()`.
3. Saves the user if all validation succeeds.
4. Logs the new user in immediately.
5. Redirects the user to the dashboard.

If validation fails, the same form is rendered again with its errors.

#### `dashboard(request)`

The `@login_required` decorator protects this view. An anonymous visitor is
sent to `LOGIN_URL`. A logged-in visitor receives `dashboard.html`.

#### `logout_view(request)`

Calls Django's `logout()` function to remove the user's authentication data
from the session, then redirects to the login page.

### `accounts/forms.py`

`UserRegisterForm` extends Django's `UserCreationForm`.

It adds an email field and uses Django's built-in `User` model. The form shows
these fields:

```text
username
email
password1
password2
```

`password1` and `password2` allow Django to check that the password was typed
the same way twice. `UserCreationForm` also hashes the password when saving.

### `accounts/models.py`

This file does not currently define a model. The app uses
`django.contrib.auth.models.User` instead.

### `accounts/admin.py`

No custom models are registered here. Django's built-in authentication models
are available in the admin because the built-in admin and auth apps are
installed.

### `accounts/tests.py`

This file currently contains only Django's empty test placeholder. Automated
tests for registration, login, logout, and dashboard permissions have not yet
been added.

## Templates

All templates are inside `accounts/templates/accounts/`. The first `accounts`
folder is the template namespace used by `render()`; the second is the app's
template directory.

### `home.html`

Shows a welcome page. If the visitor is logged in, it shows the username,
dashboard link, and logout link. Otherwise, it shows login and registration
links.

### `login.html`

Contains a POST form with username and password fields. `{% csrf_token %}`
adds a CSRF token so Django can verify that the form came from the site.

If `login_view` sends an `error` value, the template displays it above the
form.

### `register.html`

Displays the fields generated by `UserRegisterForm` using `{{ form.as_p }}`.
It also includes a CSRF token and a link back to login.

### `dashboard.html`

Displays data from the authenticated built-in user:

- Username.
- Email.
- Account creation date.
- Last login time.

The template can use `user` because Django's authentication context
processor adds it to the template context.

### `profile.html`

This template displays more built-in user fields, including first and last
name. At the moment it is not connected to a view or URL pattern, so it is
not reachable through the application. Its final link to the `profile` URL
also refers to a URL name that does not currently exist.

## Complete Request Flows

### Opening the home page

```text
Browser: GET /
    -> authentication_/urls.py
    -> accounts.views.home
    -> accounts/templates/accounts/home.html
    -> HTML response
```

### Registering

```text
Browser: GET /register/
    -> register_view
    -> empty UserRegisterForm
    -> register.html

Browser: POST /register/
    -> submitted form data
    -> UserRegisterForm validation
    -> Django User saved in db.sqlite3
    -> login(request, user)
    -> redirect to /dashboard/
```

### Logging in

```text
Browser: POST /login/
    -> username and password
    -> authenticate()
    -> login()
    -> session cookie is sent to the browser
    -> redirect to /dashboard/
```

### Opening the dashboard

```text
Browser: GET /dashboard/
    -> login_required checks the session
    -> dashboard.html for authenticated users
    -> redirect to /login/ for anonymous users
```

### Logging out

```text
Browser: GET /logout/
    -> logout_view
    -> logout() clears authentication from the session
    -> redirect to /login/
```

## Database and Migrations

The SQLite database already exists as `db.sqlite3`. To apply Django's built-in
database migrations, run:

```bash
python manage.py migrate
```

Because `accounts/models.py` has no custom model, there are currently no app
model migrations to create. If a model is added later, use:

```bash
python manage.py makemigrations accounts
python manage.py migrate
```

## Creating an Admin User

Create a new admin user with:

```bash
python manage.py createsuperuser
```

Then visit:

```text
http://127.0.0.1:8000/admin/
```

The existing `superuser.md` file contains development credentials. Do not use
those credentials in production, and do not commit real passwords to a public
repository.

## Useful Commands

```bash
# Check the project for configuration errors
python manage.py check

# Start the local server
python manage.py runserver

# Run tests
python manage.py test

# View all available Django commands
python manage.py help
```

## Current Limitations and Next Improvements

1. Add tests in `accounts/tests.py` for successful and failed registration,
   login, logout, and dashboard access.
2. Add a `profile` view and URL, or remove the unused `profile.html` link.
3. Add a proper HTML document structure to `register.html` if the page is
   intended to be used as a complete standalone document.
4. Move `SECRET_KEY` to an environment variable before deployment.
5. Set `DEBUG = False` and configure `ALLOWED_HOSTS` for production.
6. Use a production database and HTTPS for a real deployed application.

## Short Summary

The browser sends a URL request. Django matches that URL in
`authentication_/urls.py` and `accounts/urls.py`, calls a view in
`accounts/views.py`, optionally validates a form in `accounts/forms.py`, and
finally renders an HTML template. Django's built-in authentication system
stores users in SQLite and uses sessions to remember who is logged in.