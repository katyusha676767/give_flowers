from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import get_user_model
from django.utils import timezone
User = get_user_model()
DELIVERY_CHOICES = [
    ('delivery', 'Доставка'),
    ('pickup', 'Самовывоз'),
]

PAYMENT_CHOICES = [
    ('cash', 'Наличными при получении'),
    ('card', 'Картой при получении'),
]

STORE_ADDRESSES = [
    ('Молодогвардейцев 57 к 1', 'Молодогвардейцев 57 к 1'),
    ('Улица Братьев Кашириных, 129', 'Улица Братьев Кашириных, 129'),
]

class RegisterForm(UserCreationForm):
    email = forms.EmailField(
        required=True,
        label='Электронная почта',
        widget=forms.EmailInput(attrs={'placeholder': 'example@mail.ru'})
    )
    phone = forms.CharField(
        max_length=20,
        required=True,
        label='Номер телефона',
        widget=forms.TextInput(attrs={'placeholder': '+7 (999) 999-99-99'})
    )
    first_name = forms.CharField(
        max_length=150,
        required=True,
        label='Имя',
        widget=forms.TextInput(attrs={'placeholder': 'Иван'})
    )
    last_name = forms.CharField(
        max_length=150,
        required=True,
        label='Фамилия',
        widget=forms.TextInput(attrs={'placeholder': 'Иванов'})
    )
    class Meta:
        model = User
        fields = ["username", "email", "phone", "first_name", "last_name", "password1", "password2"]
        labels = {
            'username': 'Имя пользователя',
        }
        widgets = {
            'username': forms.TextInput(attrs={'placeholder': 'ivan_ivanov'}),
        }
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['password1'].label = 'Пароль'
        self.fields['password1'].widget = forms.PasswordInput(attrs={'placeholder': '••••••••'})
        self.fields['password1'].help_text = None
        self.fields['password2'].label = 'Подтверждение пароля'
        self.fields['password2'].widget = forms.PasswordInput(attrs={'placeholder': '••••••••'})
        self.fields['password2'].help_text = None
    def clean_username(self):
        username = self.cleaned_data.get('username')
        if User.objects.filter(username=username).exists():
            raise forms.ValidationError('Пользователь с таким именем уже существует.')
        return username
    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError('Этот email уже зарегистрирован.')
        return email
    def clean_phone(self):
        phone = self.cleaned_data.get('phone')
        if User.objects.filter(phone=phone).exists():
            raise forms.ValidationError('Этот номер телефона уже зарегистрирован.')
        return phone
        
class CheckoutForm(forms.Form):
    delivery_type = forms.ChoiceField(
        choices=DELIVERY_CHOICES,
        widget=forms.RadioSelect
    )
    delivery_date = forms.DateTimeField(
        required=False,
        widget=forms.DateTimeInput(attrs={'type': 'datetime-local'})
    )
    payment_type = forms.ChoiceField(
        choices=PAYMENT_CHOICES,
        widget=forms.RadioSelect
    )
    delivery_address = forms.CharField(required=False)
    pickup_address = forms.ChoiceField(choices=STORE_ADDRESSES, required=False)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['delivery_date'].required = False
        self.fields['delivery_date'].widget.attrs.pop('required', None)

    def clean(self):
        cleaned_data = super().clean()
        delivery_type = cleaned_data.get('delivery_type')
        delivery_address = cleaned_data.get('delivery_address')

        if delivery_type == 'delivery' and not delivery_address:
            self.add_error('delivery_address', 'Укажите адрес доставки')

        return cleaned_data