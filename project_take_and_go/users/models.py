from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    class Meta:
        db_table = 'auth_user'

    class Gender(models.TextChoices):
        MALE = ('M', 'Мужской')
        FEMALE = ('F', 'Женский')
    

    avatar = models.ImageField(verbose_name='Аватар', upload_to='avatars/', null=True, blank=True)
    date_birth = models.DateField(verbose_name='Дата рождения', null=True, blank=True)
    gender = models.CharField(verbose_name='Пол', choices=Gender, null=True, blank=True)
    telegram = models.CharField(verbose_name='Telegram', null=True, blank=True)
