# Django Authentication Learning Roadmap

A step-by-step Django project for learning authentication fundamentals with server-rendered HTML and Django's built-in tools.

## Goal

Build a simple authentication system using:

- Django
- HTML and CSS templates
- Django Forms and ModelForms
- Django ORM
- Gmail SMTP
- Django's built-in authentication system

This project intentionally does not use React, Django REST Framework, or complex third-party libraries. The implementation should grow one step at a time so each Django concept can be understood before moving on.

## Learning Sequence

Work through these steps in order. Do not implement future steps automatically.

### Step 1: User Model

- Review the current `User` model.
- Prefer Django's built-in authentication system where appropriate.
- Make sure passwords are securely hashed.
- Never store plaintext passwords.

### Step 2: Registration

Build the registration flow:

```text
GET  /register/  -> display the form
POST /register/  -> validate the form
                   create the user
                   save the user securely
```

Use simple Django templates and forms.

### Step 3: Login

Build the login flow:

```text
POST /login/  -> authenticate the user
                 create a session
                 redirect to the dashboard
```

### Step 4: Logout

Build the logout flow:

```text
GET /logout/  -> destroy the session
                redirect to the login page
```

### Step 5: Protected Page

Create a simple dashboard at:

```text
/dashboard/
```

Only authenticated users should be able to access it.

### Step 6: Email Integration

Use the tested Gmail SMTP configuration.

After successful registration:

```text
Register
   |
   v
Create user
   |
   v
Generate verification token
   |
   v
Send verification email
```

### Step 7: Email Verification

Create the verification route:

```text
/verify/<token>/
```

When a user clicks the email link:

```text
token -> validate -> mark email as verified
```

Only verified users should be allowed to log in.

### Step 8: Authorization

Learn and implement:

- `login_required`
- User permissions
- User-specific data
- Protected views

### Step 9: Password Reset

Implement this only after the previous steps work:

```text
Forgot password
      |
      v
Send email
      |
      v
Open reset link
      |
      v
Set a new password
```

## Rules for Copilot and Contributors

1. Work strictly in the sequence above.
2. Do not implement future steps automatically.
3. Before changing code, inspect the existing project structure and the relevant files.
4. Explain the current behavior and the proposed change before editing.
5. Make the smallest change needed for the current step.
6. Use Django's built-in authentication APIs where they are appropriate.
7. Never store or log plaintext passwords.
8. Run a focused validation command after each change, such as `python manage.py check` or a relevant test.
9. Do not introduce React, DRF, or complex libraries unless the learning goal changes.
10. Keep unrelated refactoring out of each step.

## Local Setup

### 1. Activate the virtual environment

From the project directory:

```bash
source /home/utsav/Documents/django_project/venv/bin/activate
```

If your virtual environment is stored elsewhere, activate that environment instead.

### 2. Install dependencies

```bash
python -m pip install django python-dotenv
```

### 3. Configure environment variables

Create a local `.env` file in the project root. Do not commit it to version control.

```env
EMAIL_HOST_USER=your-gmail-address@gmail.com
EMAIL_HOST_PASSWORD=your-gmail-app-password
```

For Gmail SMTP, use a Google App Password rather than your normal Gmail password. App Passwords require two-step verification to be enabled on the Google account.

### 4. Run database migrations

```bash
python manage.py migrate
```

### 5. Check the project

```bash
python manage.py check
```

### 6. Start the development server

```bash
python manage.py runserver
```

Open <http://127.0.0.1:8000/> in a browser.

## Project Structure

```text
.
├── manage.py
├── db.sqlite3
├── accounts/
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   ├── views.py
│   ├── templates/accounts/
│   └── static/accounts/
└── form_authentication_and_email_integration/
    ├── settings.py
    ├── urls.py
    ├── asgi.py
    └── wsgi.py
```

## Security Notes

- Keep `.env` and email credentials private.
- Use Django password hashing through `create_user()` or `set_password()`.
- Do not assign a raw password directly to `user.password`.
- Keep `SECRET_KEY` private in real deployments.
- `DEBUG = True` and Django's development server are for local development only.
- Gmail SMTP credentials should never be hard-coded in source files.

## Current Learning Boundary

Complete and test one step before starting the next. At each stage, verify the URL, form behavior, redirects, authentication state, and error handling before adding more functionality.

## Implementation Locations

The README describes the plan. Add the implementation to the Django files below:

| Learning step | Main files |
|---|---|
| User model | `accounts/models.py`, migrations |
| Registration | `accounts/forms.py`, `accounts/views.py`, `accounts/urls.py`, `accounts/templates/accounts/register.html` |
| Login | `accounts/views.py`, `accounts/urls.py`, `accounts/templates/accounts/login.html` |
| Logout | `accounts/views.py`, `accounts/urls.py` |
| Protected dashboard | `accounts/views.py`, `accounts/templates/accounts/dashboard.html` |
| Email integration | `form_authentication_and_email_integration/settings.py`, `accounts/views.py` |
| Email verification | `accounts/models.py`, `accounts/views.py`, `accounts/urls.py`, templates, migrations |
| Authorization | `accounts/views.py`, models, templates |
| Password reset | `accounts/views.py`, `accounts/urls.py`, templates, email settings |

### Current Progress

The project is currently working on **Step 1: User Model**.

Before moving to registration, replace the custom plaintext-password approach with Django's built-in authentication system. The implementation should use Django's password hashing APIs and should never compare or save raw passwords. After Step 1 is complete, update this section to:

```text
Current step: Step 2 - Registration
Completed: Step 1 - User Model
```

Keep progress notes here, but keep Python, HTML, and CSS implementation in the project files listed above.
