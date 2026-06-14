from django.db import models
from django.utils.text import slugify
from pytils.translit import slugify


# Create your models here.
class Articles(models.Model):
    title = models.CharField('Название', max_length=250)
    slug = models.SlugField(unique=True, db_index=True, verbose_name="URL", null=False, blank=False)
    anons = models.CharField('Анонс', max_length=250)
    full_text = models.TextField('Статья')
    date = models.DateTimeField('Дата публикации')

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title  # забыл где именно эта фигня выводит

    def get_absolute_url(self):
        return f'/news/{self.slug}' # да и для че это тоже забыл. хотя это ведь получает адрес новости с опред айди (теперь слагом)


    class Meta:
        verbose_name = 'Новость'
        verbose_name_plural = 'Новости'
        ordering = ['id']






