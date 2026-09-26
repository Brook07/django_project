from django import forms
from django.contrib.auth.forms import PasswordChangeForm
from django.contrib.auth.forms import SetPasswordForm
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class UserForm(UserCreationForm):

    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = [
                'username',
                'email',
                'password1',
                'password2',
                ]


class ForgotPasswordForm(forms.Form):
    email = forms.EmailField(required=True)


class VerifyOTPForm(forms.Form):
    otp = forms.CharField(
        min_length=6,
        max_length=6,
        required=True,
        widget=forms.TextInput(attrs={'inputmode': 'numeric'}),
    )


class ResetPasswordForm(SetPasswordForm):
    pass


class ChangeUserPasswordForm(PasswordChangeForm):
    pass
        
        