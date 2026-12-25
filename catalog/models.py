from django.db import models


class Category(models.Model):
    name = models.CharField(
        max_length=150, verbose_name='Наименование категории', help_text='Введите наименование категории'
    )
    description = models.TextField(
        null=True, blank=True, verbose_name='Описание категории', help_text='Напишите что-нибудь'
    )

    def __str__(self):
        return f'{self.name}'

    class Meta:
        verbose_name = 'категория'
        verbose_name_plural = 'категории'
        ordering = ['name']


class Product(models.Model):
    name = models.CharField(
        max_length=150, verbose_name='Наименование продукта', help_text='Введите наименование продукта'
    )
    description = models.TextField(
        null=True, blank=True, verbose_name='Описание продукта', help_text='Напишите что-нибудь'
    )
    image = models.ImageField(
        upload_to='media/image_products',
        null=True,
        blank=True,
        verbose_name='Изображение',
        help_text='Загрузите изображение продукта',
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        verbose_name='Категория',
        help_text='Присвойте категорию продукту',
        related_name='products',
    )
    price = models.DecimalField(
        max_digits=10, decimal_places=2, verbose_name='Цена', help_text='Назначьте цену для продукта'
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Дата изменения')

    def __str__(self):
        return f'{self.name}'

    class Meta:
        verbose_name = 'продукт'
        verbose_name_plural = 'продукты'
        ordering = ['name', 'created_at', 'updated_at', 'category', 'price']
