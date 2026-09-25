from django import forms
from django.forms import ModelForm, PasswordInput
from .models import User

class UserForm(UserCreationForm):

    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ['username', 'email','password1', 'password2']
        
        widgets = {
            'password1': PasswordInput(),
            'password2': PasswordInput(),
        }