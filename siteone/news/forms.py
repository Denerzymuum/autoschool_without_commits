from .models import Articles
from django.forms import ModelForm, TextInput, DateTimeInput, Textarea

class ArticlesForm(ModelForm):
    class Meta:
        model = Articles
        # fields = '__all__'
        fields = ['title', 'anons', 'full_text', 'date']
        widgets = {
            "title": TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'название статьи'
            }),
            "anons": TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'название анонса'
            }),
            "full_text": Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'текст статьи'
            }),
            "date": DateTimeInput(attrs={
                'class': 'form-control',
                'placeholder': 'дата и время публикации',
                'type': 'datetime-local'  # Используется встроенный в HTML5 селектор времени
            }),
        }