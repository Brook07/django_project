from django.shortcuts import render, redirect
from .models import User
from .forms import UserForm

# Create your views here.
def signup(request):
    return render(request, 'accounts/signup.html')

def login(request):
    return render(request, 'accounts/login.html')

def logout(request):
    return render(request, 'accounts/logout.html')


def register(request):

    if request.method == 'POST':
        form = UserForm(request.POST)

        if form.is_valid():
            form.save() 
            return redirect('register')

    else:
        form = UserForm()

    return render(request, 'accounts/register.html', {'form': form})