from django import forms

from .models import HelpPost


class HelpPostForm(forms.ModelForm):
    class Meta:
        model = HelpPost
        fields = ["kind", "category", "title", "description", "town"]
