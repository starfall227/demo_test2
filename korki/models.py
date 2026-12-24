from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.
class Polzovatel(AbstractUser):
    fio = models.CharField(max_length=255, verbose_name='ФИО')
    telefon = models.CharField(max_length=15, verbose_name='Телефон')
    pochta = models.EmailField(unique=True, verbose_name='Электронная почта')
    data_rojdeniya = models.DateField(blank=True, null=True, verbose_name='Дата рождения')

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
    VYBOR = [
        ('angl_yaz', 'Английский язык'),
        ('prog_nach', 'Программирование для начинающих'),
        ('kvalif', 'Повышение квалификации'),
    ]

    polzovatel = models.ForeignKey(Polzovatel, on_delete=models.CASCADE)
    kyrs_imya = models.CharField(max_length=255, choices=VYBOR)
    start_data = models.DateField()
    oplata_metod = models.CharField(max_length=150, choices=OPLATA)
    status = models.CharField(max_length=150, choices=STATUS, default='novaya')

class Otziv(models.Model):
    polzovatel = models.ForeignKey(Polzovatel, on_delete=models.CASCADE)
    zayavka = models.ForeignKey(Zayavka, on_delete=models.CASCADE)
    ocenka = models.PositiveSmallIntegerField()
    komment = models.TextField()