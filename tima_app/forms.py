from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm,AuthenticationForm

from .models import tima3
from .models import *
from django.forms import TextInput, PasswordInput




class ProductForm(forms.ModelForm):
    class Meta:
        model = tima3
        fields = '__all__'
        labels = {
            'name': '',
            'image': '',
            'category': '',
        }
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control custom-input',
                'placeholder': 'Введите название товара'
            }),
            'image': forms.ClearableFileInput(attrs={
                'class': 'form-control custom-input',
                'placeholder': 'Загрузите фото'
            }),
            'category': forms.Select(attrs={
                'class': 'form-control custom-input',
                'placeholder': 'Выберите категорию'
            }),
        }


class CreateUserForm(UserCreationForm):

    class Meta:
        model = User
        fields = ["username", "email", "password1", "password2"]
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control custom-input',
                'placeholder': 'Введите название товара'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control custom-input',
                'placeholder': 'ведите email адрес '
            }),
            'password1': forms.PasswordInput(attrs={
                'class': 'form-control custom-input',
                'placeholder': 'Ведите пароль'
            }),
            'password2': forms.PasswordInput(attrs={
                'class': 'form-control custom-input',
                'placeholder': 'Повторите пароль'
            }),
        }

class LoginForm(AuthenticationForm):
    username = forms.CharField(widget=TextInput())
    password = forms.CharField(widget=PasswordInput())


class RegisterForm(UserCreationForm):
    username = forms.CharField(
        widget=forms.TextInput(attrs={'class': 'input-field', 'placeholder': 'Username'})
    )
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={'class': 'input-field', 'placeholder': 'Email'})
    )
    password1 = forms.CharField(
        widget=forms.PasswordInput(attrs={'class': 'input-field', 'placeholder': 'Password'})
    )
    password2 = forms.CharField(
        widget=forms.PasswordInput(attrs={'class': 'input-field', 'placeholder': 'Confirm Password'})
    )

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']