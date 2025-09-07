from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


class Category(models.Model):
    name = models.CharField(verbose_name='Название', max_length=255)
    descr = models.TextField(verbose_name='Описание')
    slug = models.SlugField(verbose_name='Слаг', null=True)


    def __str__(self):
        return self.name


class Tag(models.Model):
    name = models.CharField(verbose_name='Название', max_length=255)
    descr = models.TextField(verbose_name='Описание')
    slug = models.SlugField(verbose_name='Слаг', null=True)


    def __str__(self):
        return self.name


class Product(models.Model):
    name = models.CharField(verbose_name='Название', max_length=255)
    descr = models.TextField(verbose_name='Описание')
    weight = models.IntegerField(verbose_name='Вес/Объем', null=True)
    price = models.IntegerField(verbose_name='Цена')
    rating = models.IntegerField(verbose_name='Рейтинг', null=True,
                                 validators=(MinValueValidator(0), MaxValueValidator(100)))
    available = models.BooleanField(verbose_name='Наличие', default=True)
    slug = models.SlugField(verbose_name='Слаг', null=True)
    category = models.ForeignKey(verbose_name='Категория', to=Category, null=True, on_delete=models.SET_NULL)
    tags = models.ManyToManyField(verbose_name='Тэги', to=Tag)
    image = models.ImageField(verbose_name='Изображение', null=True, upload_to='images')


    def __str__(self):
        return self.name