
from django import forms
from .models import BirthdayWish, BirthdayWishMessage

class BirthdayWishForm(forms.ModelForm):

    class Meta:
        model = BirthdayWish

        fields = [
            'recipient_name',
            'sender_name',
            'title',
            'message',
            'photo',
            'language',
            'theme',
        ]

        widgets = {
            'recipient_name': forms.TextInput(attrs={
                'placeholder': 'Enter birthday person name'
            }),

            'sender_name': forms.TextInput(attrs={
                'placeholder': 'Your name'
            }),

            'title': forms.TextInput(attrs={
                'placeholder': 'Happy Birthday!'
            }),

            'message': forms.Textarea(attrs={
                'placeholder': 'Write your birthday message...',
                'rows': 5
            }),
        }

class BirthdayWishMessageForm(forms.ModelForm):

    class Meta:
        model = BirthdayWishMessage
        fields = ['message']

        widgets = {
            'message': forms.Textarea(attrs={
                'placeholder': 'Write another birthday message...',
                'rows': 4,
            }),
        }
