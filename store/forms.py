from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Product, Order


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = [
            'category', 'name', 'slug', 'short_description',
            'description', 'price', 'image', 'image_url', 'stock', 'is_popular'
        ]
        widgets = {
            'category': forms.Select(attrs={'class': 'form-select dark-input'}),
            'name': forms.TextInput(attrs={'class': 'form-control dark-input', 'placeholder': 'NVIDIA GeForce RTX 5080'}),
            'slug': forms.TextInput(attrs={'class': 'form-control dark-input', 'placeholder': 'nvidia-geforce-rtx-5080'}),
            'short_description': forms.TextInput(attrs={'class': 'form-control dark-input', 'placeholder': '16GB GDDR7, DLSS 4, PCIe 5.0'}),
            'description': forms.Textarea(attrs={'class': 'form-control dark-input', 'rows': 4}),
            'price': forms.NumberInput(attrs={'class': 'form-control dark-input', 'step': '0.01'}),
            'image': forms.ClearableFileInput(attrs={'class': 'form-control dark-input'}),
            'image_url': forms.URLInput(attrs={'class': 'form-control dark-input', 'placeholder': 'https://...'}),
            'stock': forms.NumberInput(attrs={'class': 'form-control dark-input'}),
            'is_popular': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }


class OrderCreateForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ['full_name', 'email', 'phone', 'address']
        widgets = {
            'full_name': forms.TextInput(attrs={'class': 'form-control dark-input', 'placeholder': 'Иван Иванов'}),
            'email': forms.EmailInput(attrs={'class': 'form-control dark-input', 'placeholder': 'ivan@example.com'}),
            'phone': forms.TextInput(attrs={'class': 'form-control dark-input', 'placeholder': '+7 (999) 123-45-67'}),
            'address': forms.TextInput(attrs={'class': 'form-control dark-input', 'placeholder': 'Город, улица, дом, квартира'}),
        }


class UserRegisterForm(UserCreationForm):
    email = forms.EmailField(required=True, label='Email')
    first_name = forms.CharField(max_length=50, required=True, label='Имя')
    last_name = forms.CharField(max_length=50, required=False, label='Фамилия')

    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'password1', 'password2']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control dark-input'
