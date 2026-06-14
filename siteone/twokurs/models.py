from django.db import models
from django.contrib.auth.models import AbstractUser, User
from PIL import Image

from django.contrib.auth.models import AbstractUser, Group

from django.contrib.auth.models import Group as BaseGroup
from django.core.validators import MinValueValidator, MaxValueValidator
from django.db.models import Avg


def get_default_image(): # функция то ли из нейросети то ли из 3 курса, которая достает дефолт изображение.
    return 'no-photo.png'


class Category(models.Model):
    title = models.CharField(max_length=200, verbose_name='Название')
    description = models.TextField(verbose_name='Описание')
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Стоимость')
    photo = models.ImageField(upload_to='photos/', verbose_name='Фото', default=get_default_image)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'Категория обучения'
        verbose_name_plural = 'Категории обучения'


class Cars(models.Model):
    name = models.CharField('Название', max_length=250)
    year = models.IntegerField('Год выпуска')
    transmission = models.CharField('Коробка передач', null=True, blank=True, max_length=50, choices=[('МКПП', 'Механическая'), ('АКПП', 'Автоматическая')])
    description = models.TextField('Описание', null=True, blank=True,)
    image = models.ImageField(upload_to='images/', default=get_default_image)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True, verbose_name='Категория обучения')


    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Автомобиль'
        verbose_name_plural = 'Автомобили'


class Instructors(models.Model):
    name = models.CharField('Имя инструктора', max_length=250)
    age = models.IntegerField('Возраст')
    experience = models.IntegerField('Стаж')
    short_bio = models.TextField('Краткая биография')
    smokes = models.BooleanField('Курит', default=False)
    car = models.ForeignKey(Cars, on_delete=models.SET_NULL, null=True, blank=True, verbose_name='Машина')
    image = models.ImageField(upload_to='images/', default=get_default_image)
    rating = models.FloatField(null=True, blank=True, verbose_name='Рейтинг инструктора')

    def update_rating(self): # Для обновления рейтинга. Но обновляет с запозданием Проблема возможно том, что оно
        # по факту не вызывается в функции save_user и вызывается исключительно вместе с Instructors.
        # пока я так себе понимаю, когда именно вызывается Instructors. Но видимо из-за этого рейтинг обновляется с
        # запозданием
        reviews = Reviews.objects.filter(instructor=self)
        if reviews.exists():
            avg_rating = reviews.aggregate(Avg('rating'))['rating__avg']
            self.rating = avg_rating
        else:
            self.rating = None  # Устанавливаем None, если нет отзывов
        self.save()

    def __str__(self):
        return f' {self.name}'

    class Meta:
        verbose_name = 'Инструктор'
        verbose_name_plural = 'Инструкторы'


# class Students(AbstractUser):
#     phone_number = models.CharField('Номер телефона', max_length=15, unique=True)
#
#     age = models.IntegerField('Возраст')
#     group = models.CharField('Группа', max_length=100)
#     password = models.CharField('Пароль', max_length=128)
#     # car = models.ForeignKey('Cars', on_delete=models.SET_NULL, null=True, blank=True)
#     # instructor = models.ForeignKey('Instructors', on_delete=models.SET_NULL, null=True, blank=True)
#
#     # Добавляем related_name в поля groups и user_permissions
#     groups = models.ManyToManyField(
#         'auth.Group',
#         related_name='students',
#         blank=True,
#         help_text='The groups this user belongs to. A user will get all permissions granted to each of their groups.',
#         verbose_name='groups'
#     )
#     user_permissions = models.ManyToManyField(
#         'auth.Permission',
#         related_name='students',
#         blank=True,
#         help_text='Specific permissions for this user.',
#         verbose_name='user permissions'
#     )
#
#     def __str__(self):
#         return self.username + self.age
#
#     class Meta:
#         verbose_name = 'Студент'
#         verbose_name_plural = 'Студенты'


class Reviews(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='Студент, оставивший отзыв')
    instructor = models.ForeignKey(Instructors, on_delete=models.CASCADE, verbose_name='Инструктор, который упоминается в отзыве')
    car = models.ForeignKey(Cars, on_delete=models.CASCADE, verbose_name='Машина, которая упоминается в отзыве')
    text = models.TextField('Текст отзыва')
    rating = models.IntegerField('Оценка', validators=[MinValueValidator(1), MaxValueValidator(10)])
    creation_date = models.DateTimeField(auto_now_add=True)

    def save_user(self, request, *args, **kwargs): # узнаёт пользователя, который написал отзыв. Из нейросети
        if not self.pk or request.method == 'POST':  # Проверяем, что объект нового или обновляется
            self.user = request.user  # Устанавливаем текущего пользователя как автора отзыва
            self.instructor.update_rating()  # Обновляем рейтинг инструктора
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Отзыв от {self.user} на инструктора {self.instructor.name} и машину {self.car.name}"

    class Meta:
        verbose_name = 'Отзыв'
        verbose_name_plural = 'Отзывы'


class Group(BaseGroup): # Перезаданный при помощи нейросети базовый класс Group
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, related_name='groups')
    list_of_lessons = models.TextField(blank=True, null=True)
    creation_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Группа'
        verbose_name_plural = 'Группы'




class Office(models.Model):
    name = models.CharField(max_length=255)
    address = models.CharField(max_length=255, blank=True, null=True)
    phone_number = models.CharField(max_length=20, blank=True, null=True)
    working_hours = models.CharField(max_length=255, blank=True, null=True)
    photo_1 = models.ImageField(upload_to='photos/', blank=True, null=True)
    photo_2 = models.ImageField(upload_to='photos/', blank=True, null=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Офис'
        verbose_name_plural = 'Офисы'


class Question(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='Студент, задавший вопрос')
    question_text = models.TextField('Текст вопроса')
    question_time = models.DateTimeField(auto_now_add=True)
    answer_text = models.TextField(blank=True, null=True)
    answer_time = models.DateTimeField(blank=True, null=True)

    def __str__(self):
        return self.question_text

    def save_user_q(self, request, *args, **kwargs): # узнаёт пользователя, который написал отзыв. Из нейросети
        if not self.pk or request.method == 'POST':  # Проверяем, что объект нового или обновляется
            self.user = request.user  # Устанавливаем текущего пользователя как автора отзыва
        super().save(*args, **kwargs)


    class Meta:
        verbose_name = 'Вопрос'
        verbose_name_plural = 'Вопросы'