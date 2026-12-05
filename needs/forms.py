
from django import forms
from .models import Need, Reply


class NeedForm(forms.ModelForm):
    class Meta:
        model = Need
        fields = ['title', 'description', 'town']

        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'What do you need?'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 5,
                'placeholder': 'Describe what you need...'
            }),
            'town': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your town'
            }),
        }


class ReplyForm(forms.ModelForm):
    class Meta:
        model = Reply
        fields = ['message']

        widgets = {
            'message': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Write your reply...'
            }),
        }
