from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django import forms


class RegisterUserForm(UserCreationForm):
    email = forms.EmailField(max_length=100, help_text='Введите email')

    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Переопределяем help_text для username
        self.fields['username'].help_text = 'Придумайте никнейм'
        # Переопределяем help_text для password1
        self.fields['password1'].help_text = 'Придумайте надежный пароль'
        # Переопределяем help_text для password2
        self.fields['password2'].help_text = 'Подтвердите пароль'
