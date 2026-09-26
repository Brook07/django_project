# Password Management Implementation Sequence

This project uses Django's built-in `auth.User` (the model used by the current forms and `authenticate()`), Gmail SMTP, and server-rendered templates. Implement and test each step before moving to the next.

## 1. Add the OTP model

In `accounts/models.py`, add `PasswordResetOTP` with `email`, `otp_hash`, `expires_at`, `attempts`, `verified_at`, `used_at`, and `created_at`. Store only the hashed OTP; index `email` and delete expired rows through cleanup. Do not use the unused `accounts.User` model for authentication.

Run:

```bash
python manage.py makemigrations accounts
python manage.py migrate
```

## 2. Add forms

In `accounts/forms.py`, add:

- `ForgotPasswordForm`: email.
- `VerifyOTPForm`: six-digit OTP.
- `SetNewPasswordForm`: new password and confirmation, using Django password validators.
- `ChangePasswordForm`: use Django's built-in `PasswordChangeForm`.

## 3. Add OTP and email logic

In `accounts/views.py` or a small `accounts/services.py` helper:

1. Normalize the submitted email.
2. Generate a cryptographically secure six-digit value with `secrets.randbelow(1_000_000)` and left-pad it; replace any active OTP for that email.
3. Hash it with `make_password()` before saving it with a short expiry, such as 10 minutes.
4. Send the plain OTP through the existing `send_mail()` Gmail SMTP settings. Never log or save the plain OTP.
5. On verification, reject expired or used OTPs, increment attempts on failure, and lock the record after 5 failed attempts. Compare with `check_password()`.
6. After success, mark `verified_at` and store only a short-lived, session-bound reset authorization flag. Permit one password reset only, then set `used_at`.

## 4. Implement forgot-password views

Add views in `accounts/views.py`:

- `forgot_password`: GET shows the form; valid POST creates and sends an OTP, then redirects to verification. Always use a generic response so email addresses cannot be enumerated.
- `verify_otp`: validates the OTP and redirects to the new-password page only after success.
- `reset_password`: requires the session authorization, validates `SetNewPasswordForm`, calls `user.set_password()`, saves, consumes the OTP, clears reset session keys, and redirects to login.

## 5. Implement change-password view

Add `change_password`, protected by `@login_required`. Bind `PasswordChangeForm(request.user, request.POST)`, which verifies the current password and validates the new password plus confirmation. On success call `form.save()`, use `update_session_auth_hash()` to keep the user logged in, and redirect with a success message.

## 6. Add URLs

In `accounts/urls.py`, add:

```text
/forgot-password/       -> forgot_password
/verify-otp/            -> verify_otp
/reset-password/        -> reset_password
/change-password/       -> change_password (login required)
```

Keep the existing login, registration, logout, and dashboard routes unchanged.

## 7. Add templates

Create under `accounts/templates/accounts/`:

- `forgot_password.html`: email form and generic submit result.
- `verify_otp.html`: six-digit OTP form, expiry and attempt errors, and a throttled resend link.
- `reset_password.html`: new password and confirmation form.
- `change_password.html`: current, new, and confirmation password fields.

Include `{% csrf_token %}`, display form errors, preserve the existing base styling, and link to the new routes from login/dashboard as appropriate.

## 8. Security checklist

- Use Gmail App Passwords from `.env`; never hard-code or expose SMTP credentials.
- Enforce OTP expiry, a maximum of 5 attempts, one-time use, resend throttling, and cleanup of old records.
- Do not reveal whether an email exists; rate-limit forgot-password requests and OTP verification.
- Keep reset authorization in the server-side session, rotate or flush it after reset, and use HTTPS in production.
- Use `create_user()`, `set_password()`, or Django password forms; never assign plaintext to `user.password`.
- Keep CSRF protection enabled and never log passwords or OTPs.

## 9. Test in this order

Run `python manage.py check`, then `python manage.py test`. Add tests for: valid, invalid, expired, and one-time OTPs; five-attempt lockout; generic unknown-email responses; password reset with matching and mismatched passwords; old-password rejection after reset; authenticated-only change-password access; wrong current password; successful change; and session preservation. Finally test the complete Gmail email flow manually with a test account.
