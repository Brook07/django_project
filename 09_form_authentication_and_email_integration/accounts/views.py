from django.contrib.auth import authenticate
from django.contrib.auth import login as auth_login
from django.contrib.auth import logout as auth_logout
from django.contrib.auth.decorators import login_required
from django.core.mail import send_mail
from django.shortcuts import redirect, render

from .forms import UserForm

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
