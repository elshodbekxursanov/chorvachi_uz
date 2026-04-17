# forms.py
from django import forms
from .models import Ad
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User


class AdForm(forms.ModelForm):
    class Meta:
        model = Ad
        # ✅ location qo'shildi
        fields = ['title', 'description', 'price', 'category', 'location', 'phone', 'image']

        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': ' '  # Floating label uchun
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': ' '
            }),
            'price': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': ' '
            }),
            'category': forms.Select(attrs={
                'class': 'form-select'
            }),
            # ✅ Location uchun maxsus widget (icon bilan ishlashi uchun)
            'location': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': ' ',
                'id': 'location-input'
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': ' ',
                'type': 'tel',
                'pattern': '[0-9+\-\s()]*'
            }),
            'image': forms.ClearableFileInput(attrs={
                'class': 'form-control',
                'accept': 'image/*'
            }),
        }

        # Maydonlar uchun yordamchi matnlar
        labels = {
            'title': 'E\'lon sarlavhasi',
            'description': 'Batafsil ma\'lumot',
            'price': 'Narxi (so\'m)',
            'category': 'Kategoriya',
            'location': 'Manzil / Hudud',
            'phone': 'Telefon raqam',
            'image': 'Molning rasmi',
        }


class RegisterForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'password1', 'password2']
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Username'}),
            'password1': forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Parol'}),
            'password2': forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Parolni tasdiqlang'}),
        }