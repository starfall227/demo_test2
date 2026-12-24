from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.core.validators import RegexValidator
from .models import Polzovatel, Zayavka, Otziv

class RegistraciyaForm(UserCreationForm):
    username = forms.CharField(
        label='Логин',
        min_length=6,
        validators=[RegexValidator(r'^[a-zA-Z0-9]+$', 'Только латиница и цифры (не менее 6 символов)')]
    )
    fio = forms.CharField(
        label='ФИО',
        validators=[RegexValidator(r'^[А-Яа-яЁё\s]+$', 'Только кириллица и пробелы')]
    )
    telefon = forms.CharField(
        label='Телефон',
        widget=forms.TextInput(attrs={'placeholder': '8(XXX)XXX-XX-XX'}),
        validators=[RegexValidator(r'^8\(\d{3}\)\d{3}-\d{2}-\d{2}$', 'Формат: 8(XXX)XXX-XX-XX')]
    )
    pochta = forms.EmailField(label='Электронная почта')
    password1 = forms.CharField(label='Пароль', min_length=8, widget=forms.PasswordInput)
    password2 = forms.CharField(label='Повторите пароль', min_length=8, widget=forms.PasswordInput)

    class Meta:
        model = Polzovatel
        fields = ('username', 'fio', 'telefon', 'pochta', 'data_rojdeniya')

class LoginForm(AuthenticationForm):
    username = forms.CharField(label='Логин')
    password = forms.CharField(label='Пароль', widget=forms.PasswordInput)

class ZayavkaForm(forms.ModelForm):
    class Meta:
        model = Zayavka
        fields = ('kyrs_imya', 'start_data', 'oplata_metod')
        labels = {
            'kyrs_imya': 'Наименование курса',
            'start_data': 'Желаемая дата начала',
            'oplata_metod': 'Способ оплаты',
        }
        widgets = {
            'start_data': forms.DateInput(attrs={'type': 'date'}),
            'oplata_metod': forms.RadioSelect(),
        }

class OtzivForm(forms.ModelForm):
    class Meta:
        model = Otziv
        fields = ('ocenka', 'komment')
        labels = {
            'ocenka': 'Оценка (1-5)',
            'komment': 'Отзыв',
        }
        widgets = {
            'ocenka': forms.Select(choices=[(chislo, str(chislo)) for chislo in range(1,6)])
        }