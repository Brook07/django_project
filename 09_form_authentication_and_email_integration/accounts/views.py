from django.shortcuts import render, redirect
from .models import User
from .forms import UserForm

# Create your views here.
def signup(request):
    return redirect('register')

def login(request):
    error = None

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = User.objects.filter(username=username, password=password).first()

        if user:
            request.session['username'] = user.username
            return redirect('dashboard')

        error = 'Invalid username or password.'

    return render(request, 'accounts/login.html', {'error': error})

def dashboard(request):
    username = request.session.get('username')
    if not username:
        return redirect('login')

    return render(request, 'accounts/dashboard.html', {'username': username})

def logout(request):
    return render(request, 'accounts/logout.html')


def register(request):

    if request.method == 'POST':
        form = UserForm(request.POST)

        if form.is_valid():
            form.save() 
            return redirect('login')

    else:
        form = UserForm()

    return render(request, 'accounts/register.html', {'form': form})


from django.core.mail import send_mail
from django.shortcuts import render


def test_email(request):

    send_mail(
        'Test Email',
        'Hello! This email was sent from Django.',
        'yourgmail@gmail.com',
        ['your_other_email@gmail.com'],
    )

    return render(request, 'accounts/email_success.html')