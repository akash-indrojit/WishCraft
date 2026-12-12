
from django import forms
from .models import BirthdayWish


class BirthdayWishForm(forms.ModelForm):

    title = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={
            'placeholder': 'Happy Birthday! (Optional)'
        })
    )

    class Meta:
        model = BirthdayWish

        fields = [
            'recipient_name',
            'sender_name',
            'title',
            'message',
            'background_photo',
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

            'message': forms.Textarea(attrs={
                'placeholder': 'Write your birthday message...',
                'rows': 5
            }),

        }
