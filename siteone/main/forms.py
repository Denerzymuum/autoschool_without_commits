from django.contrib.auth.models import User

from .models import Application
from django.forms import ModelForm, TextInput, DateTimeInput, Textarea, CheckboxInput, Select, ValidationError, PasswordInput
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django import forms

class ApplicationForm(ModelForm):
    class Meta:
        model = Application
        fields = ['phone_number', 'alternative_contact', 'comment', ]
        widgets = {
            'phone_number': TextInput(attrs={
                'class': 'modal-form-input-large',
                'placeholder': 'Номер телефона'
            }),
            'alternative_contact': TextInput(attrs={
                'class': 'modal-form-input-large',
                'placeholder': 'Альтернативный контакт'
            }),
            'comment': Textarea(attrs={
                'class': 'modal-form-input-large comment',
                'placeholder': 'Комментарий'
            }),
        }


        def clean_phone_number(self): # валидация из нейросети, но прям как в 3 курсе
            phone_number = self.cleaned_data['phone_number']
            if not phone_number.startswith('+7') or not phone_number[1:].isdigit() or len(phone_number) != 12:
                raise ValidationError("Номер телефона должен начинаться с '+7' и содержать ровно 11 цифр.")
            return phone_number


class MyRegisterForm(UserCreationForm):
    username = forms.CharField(label='Логин', widget=forms.TextInput(attrs={'class': 'modal-form-input-large'}))
    email = forms.EmailField(label='Email', widget=forms.EmailInput(attrs={'class': 'modal-form-input-large'}))
    password1 = forms.CharField(label='Пароль', widget=forms.PasswordInput(attrs={'class': 'modal-form-input-large'}))
    password2 = forms.CharField(label='Повтор пароля', widget=forms.PasswordInput(attrs={'class': 'modal-form-input-large'}))

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']
        # widgets = {
        #     'username': TextInput(attrs={
        #         'class': 'form-control',
        #         'placeholder': 'логин'
        #     }),
        #     'password1': PasswordInput(attrs={
        #         'class': 'form-control',
        #         'placeholder': 'введите пароль'
        #     }),
        #     'password2': PasswordInput(attrs={
        #         'class': 'form-control',
        #         'placeholder': 'поддтвердитте пароль'
        #     }),
        #
        # }


class MyLoginForm(AuthenticationForm):
    username = forms.CharField(label='Логин', widget=forms.TextInput(attrs={'class': 'modal-form-input-large'}))
    password = forms.CharField(label='Пароль', widget=forms.PasswordInput(attrs={'class': 'modal-form-input-large'}))

    # class Meta:
    #     model = User
    #     fields = ['username', 'email', 'password1', 'password2']
        # widgets = {
        #     'username': TextInput(attrs={
        #         'class': 'form-control',
        #         'placeholder': 'логин'
        #     }),
        #     'password1': PasswordInput(attrs={
        #         'class': 'form-control',
        #         'placeholder': 'введите пароль'
        #     }),
        #     'password2': PasswordInput(attrs={
        #         'class': 'form-control',
        #         'placeholder': 'поддтвердитте пароль'
        #     }),
        #
        # }