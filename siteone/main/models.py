from django.db import models
from django.core.validators import RegexValidator
# Create your models here.







class Application(models.Model):
    phone_regex = RegexValidator(
        regex=r'^\+7\d{10}$',
        message="Номер телефона должен начинаться с '+7' и содержать ровно 11 цифр."
    )
    phone_number = models.CharField(
        max_length=12,
        validators=[phone_regex],
        blank=False,
        null=False
    )
    # phone_number = models.CharField(max_length=15, blank=False, null=False)
    alternative_contact = models.CharField(max_length=255, blank=True, null=True)
    comment = models.TextField(blank=True, null=True)
    submission_date = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return f'Заявка от {self.phone_number}'


    class Meta:
        verbose_name = 'Заявка'
        verbose_name_plural = 'Заявки'






