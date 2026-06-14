from django.contrib.auth.models import User


from django.forms import ModelForm, TextInput, DateTimeInput, Textarea, CheckboxInput, Select, ValidationError, PasswordInput
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django import forms



from .models import Reviews, Question, Instructors, Cars
from django.core.validators import MinValueValidator, MaxValueValidator


class ReviewsForm(forms.ModelForm):
    instructor = forms.ModelChoiceField(queryset=Instructors.objects.all(), label='Инструктор', widget=forms.Select(attrs={'class': 'modal-form-input-large'}))
    car = forms.ModelChoiceField(queryset=Cars.objects.all(), label='Машина', widget=forms.Select(attrs={'class': 'modal-form-input-large'}))
    text = forms.CharField(label='Текст отзыва', widget=forms.Textarea(attrs={'class': 'modal-form-input-large comment'}))
    rating = forms.IntegerField(label='Оценка', validators=[MinValueValidator(1), MaxValueValidator(10)], widget=forms.NumberInput(attrs={'class': 'modal-form-input-large'}))



    class Meta:
        model = Reviews
        fields = ['instructor', 'car', 'text', 'rating']


class QuestionForm(forms.ModelForm):
    question_text = forms.CharField(label='Текст вопроса', widget=forms.Textarea(attrs={'class': 'modal-form-input-large comment'}))
    class Meta:
        model = Question
        fields = ['question_text']