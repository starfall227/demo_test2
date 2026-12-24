from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.
class Polzovatel(AbstractUser):
    fio = models.CharField(max_length=255, verbose_name='ФИО')
    telefon = models.CharField(max_length=15, verbose_name='Телефон')
    pochta = models.EmailField(unique=True, verbose_name='Электронная почта')

class Zayavka(models.Model):
    STATUS = [
        ('novaya', 'Новая'),
        ('process', 'Идёт обучение'),
        ('konec', 'Обучение завершено'),
    ]
    OPLATA = [
        ('nalik', 'Наличными'),
        ('perevod', 'По номеру телефона'),
    ]

    polzvoatel = models.ForeignKey(Polzovatel, on_delete=models.CASCADE)
    kyrs_imya = models.CharField(max_length=255)
    start_data = models.DateField()
    data_rojdeniya = models.DateField()