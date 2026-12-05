from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.models import User
from django.db import transaction

from .models import Profile


class BootstrapFormMixin:
    """Add Bootstrap classes to every widget."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control'


class RegisterForm(BootstrapFormMixin, UserCreationForm):
    email = forms.EmailField(max_length=254)
    phone = forms.CharField(max_length=20)
    town = forms.CharField(max_length=100)

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ('username', 'email')

    field_order = ('username', 'email', 'password1', 'password2', 'phone', 'town')

    @transaction.atomic
    def save(self, commit=True):
        user = super().save(commit=commit)
        if commit:
            # The post_save signal has already created the profile.
            user.profile.phone = self.cleaned_data['phone']
            user.profile.town = self.cleaned_data['town']
            user.profile.save()
        return user


class LoginForm(BootstrapFormMixin, AuthenticationForm):
    pass


class ProfileForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = Profile
        fields = ('phone', 'town')
