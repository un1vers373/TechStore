from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse


class Category(models.Model):
    name = models.CharField('Название категории', max_length=120, unique=True)
    slug = models.SlugField('URL-метка', max_length=140, unique=True)
    description = models.TextField('Описание', blank=True)
    image_url = models.URLField('URL изображения категории', blank=True)

    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'
        ordering = ['id']

    def __str__(self):
        return self.name


class Product(models.Model):
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name='products',
        verbose_name='Категория'
    )
    name = models.CharField('Название товара', max_length=200)
    slug = models.SlugField('URL-метка', max_length=220, unique=True)
    short_description = models.CharField('Краткое описание', max_length=255)
    description = models.TextField('Полное описание и характеристики')
    price = models.DecimalField('Цена ($)', max_digits=10, decimal_places=2)
    image = models.ImageField('Загрузить фото', upload_to='products/', blank=True, null=True)
    image_url = models.URLField('Или ссылка на фото (URL)', blank=True)
    stock = models.PositiveIntegerField('Остаток на складе', default=10)
    is_popular = models.BooleanField('Популярный товар', default=False)
    created_at = models.DateTimeField('Дата добавления', auto_now_add=True)

    class Meta:
        verbose_name = 'Товар'
        verbose_name_plural = 'Товары'
        ordering = ['-created_at']

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('product_detail', kwargs={'slug': self.slug})

    @property
    def get_image(self):
        if self.image:
            return self.image.url
        if self.image_url:
            return self.image_url
        return 'https://images.unsplash.com/photo-1587202372775-e229f172b9d7?auto=format&fit=crop&w=800&q=80'


class Order(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Ожидает оплаты'),
        ('paid', 'Оплачен'),
        ('cancelled', 'Отменён'),
    ]

    user = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='orders',
        verbose_name='Пользователь'
    )
    full_name = models.CharField('ФИО получателя', max_length=150)
    email = models.EmailField('Email')
    phone = models.CharField('Телефон', max_length=30)
    address = models.CharField('Адрес доставки', max_length=255)
    total_amount = models.DecimalField('Сумма заказа ($)', max_digits=10, decimal_places=2, default=0)
    status = models.CharField('Статус', max_length=20, choices=STATUS_CHOICES, default='pending')
    stripe_session_id = models.CharField('Stripe Session ID', max_length=255, blank=True)
    created_at = models.DateTimeField('Дата создания', auto_now_add=True)

    class Meta:
        verbose_name = 'Заказ'
        verbose_name_plural = 'Заказы'
        ordering = ['-created_at']

    def __str__(self):
        return f'Заказ #{self.id} — {self.full_name} ({self.get_status_display()})'


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.SET_NULL, null=True)
    product_name = models.CharField('Название товара', max_length=200)
    price = models.DecimalField('Цена за шт. ($)', max_digits=10, decimal_places=2)
    quantity = models.PositiveIntegerField('Количество', default=1)

    def __str__(self):
        return f'{self.product_name} x{self.quantity}'

    @property
    def subtotal(self):
        return self.price * self.quantity
