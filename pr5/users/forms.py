import re
from urllib.parse import urlsplit
from django import forms
from .models import User


class Login(forms.Form):
    email = forms.EmailField(label="Почта")
    password = forms.CharField(label="Пароль", widget=forms.PasswordInput)


class Registration(forms.ModelForm):
    password = forms.CharField(label="Пароль", widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ["name", "surname", "email", "password"]

    def clean_email(self):
        email = self.cleaned_data["email"].lower()
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("Почта уже занята")
        return email


class GithubForm(forms.ModelForm):
    def clean_github_url(self):
        url = self.cleaned_data["github_url"]
        if url and (
            urlsplit(url).hostname not in ("github.com", "www.github.com")
            or urlsplit(url).scheme not in ("http", "https")
        ):
            raise forms.ValidationError("Нужна ссылка на GitHub")
        return url


class Profile(GithubForm):
    class Meta:
        model = User
        fields = ["name", "surname", "avatar", "about", "phone", "github_url"]

    def clean_phone(self):
        phone = self.cleaned_data["phone"]
        if not phone:
            return None
        if not re.fullmatch(r"(?:8|\+7)[0-9]{10}", phone):
            raise forms.ValidationError("Введите 8XXXXXXXXXX или +7XXXXXXXXXX")
        return "+7" + phone[-10:]
