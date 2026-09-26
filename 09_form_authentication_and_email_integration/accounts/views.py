
import secrets
from datetime import timedelta
from django.utils import timezone

from django.contrib.auth import get_user_model, update_session_auth_hash
from django.contrib.auth.hashers import make_password, check_password
from django.contrib.auth import authenticate
from django.contrib.auth import login as auth_login
from django.contrib.auth import logout as auth_logout
from django.contrib.auth.decorators import login_required
from django.core.mail import send_mail
from django.shortcuts import redirect, render

from .forms import ChangeUserPasswordForm, ForgotPasswordForm, VerifyOTPForm, ResetPasswordForm
from .models import PasswordResetOTP

from .forms import ForgotPasswordForm, UserForm

from django.contrib import messages

# Create your views here.
def signup(request):
    return redirect('register')

def login(request):
    error = None

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username, 
            password=password,
            )

        
        if user is not None:
            auth_login(request, user)
            return redirect('dashboard')

        error = 'Invalid username or password.'

    return render(
        request, 
        'accounts/login.html', 
        {'error': error}
        )

@login_required
def dashboard(request):
    return render(
        request,
        'accounts/dashboard.html',
        {'username': request.user.username},
    )

def logout(request):
    auth_logout(request)
    return redirect('login')


def register(request):

    if request.method == 'POST':
        form = UserForm(request.POST)

        if form.is_valid():
            user = form.save()
            send_mail(
                'Welcome to the application',
                f'Hello {user.username}, your account was created successfully.',
                None,
                [user.email],
            )
            return render(
                request,
                'accounts/email_success.html',
                {'email': user.email},
            )

    else:
        form = UserForm()

    return render(request, 'accounts/register.html', {'form': form})

def forgot_password(request):
    if request.method == 'POST':
        form = ForgotPasswordForm(request.POST)
        if form.is_valid():
          email = form.cleaned_data['email']
          # Logic to generate OTP and send email goes here
          otp = f"{secrets.randbelow(1_000_000):06d}"  # Generate a 6-digit OTP

          PasswordResetOTP.objects.create(
              email=email,
              otp_hash=make_password(otp),
              expires_at=timezone.now() + timedelta(minutes=10),
          )

          send_mail(
                'Password Reset OTP',
                f'Your OTP for password reset is: {otp}',
                None,
                [email],
          )

          request.session['reset_email'] = email  # Store email in session for later use
          return redirect('verify_otp')

    else:
        form = ForgotPasswordForm()

    return render(request, 'accounts/forgot_password.html', {'form': form})

def verify_otp(request):
    email = request.session.get("reset_email")

    if not email:
        return redirect("forgot_password")

    if request.method == "POST":
        form = VerifyOTPForm(request.POST)

        if form.is_valid():
            record = PasswordResetOTP.objects.filter(
                email=email,
                verified_at__isnull=True,
                used_at__isnull=True,
            ).order_by("-created").first()

            if not record or record.expires_at < timezone.now():
                form.add_error(None, "OTP expired or invalid.")
            elif record.attempts >= 5:
                form.add_error(None, "Too many attempts.")
            elif not check_password(form.cleaned_data["otp"], record.otp_hash):
                record.attempts += 1
                record.save(update_fields=["attempts"])
                form.add_error(None, "OTP expired or invalid.")
            else:
                record.verified_at = timezone.now()
                record.save(update_fields=["verified_at"])
                request.session["reset_verified"] = True
                return redirect("reset_password")
    else:
        form = VerifyOTPForm()

    return render(request, "accounts/verify_otp.html", {"form": form})

def reset_password(request):
    if not request.session.get("reset_verified"):
        return redirect("forgot_password")

    email = request.session["reset_email"]
    user = get_user_model().objects.filter(email=email).first()

    if request.method == "POST":
        form = ResetPasswordForm(user, request.POST)

        if form.is_valid():
            form.save()

            PasswordResetOTP.objects.filter(
                email=email,
                verified_at__isnull=False,
                used_at__isnull=True,
            ).update(used_at=timezone.now())

            messages.success(
            request,
        "Your password was reset successfully.",
    )

            request.session.flush()
            return redirect("login")
    else:
        form = ResetPasswordForm(user)

    return render(request, "accounts/reset_password.html", {"form": form})

@login_required
def change_password(request):
    if request.method == "POST":
        form = ChangeUserPasswordForm(request.user, request.POST)

        if form.is_valid():
            form.save()
            update_session_auth_hash(request, request.user)

            messages.success(
                request,
                "Your password was changed successfully.",
            )

            return redirect("dashboard")
    else:
        form = ChangeUserPasswordForm(request.user)

    return render(
        request,
        "accounts/change_password.html",
        {"form": form},
    )