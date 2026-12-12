
import uuid
from django.db import models


class BirthdayWish(models.Model):

    LANGUAGE_CHOICES = [
        ('en', 'English'),
        ('bn', 'Bangla'),
    ]

    THEME_CHOICES = [
        ('romantic', 'Romantic'),
        ('cute', 'Cute'),
        ('royal', 'Royal'),
        ('minimal', 'Minimal'),
        ('floral', 'Floral'),
        ('dark', 'Dark'),
        ('pastel', 'Pastel'),
        ('party', 'Party'),
        ('elegant', 'Elegant'),
        ('surprise', 'Surprise'),
    ]

    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )

    recipient_name = models.CharField(max_length=100)
    sender_name = models.CharField(max_length=100)

    title = models.CharField(
        max_length=200,
        blank=True
    )

    message = models.TextField()

    photo = models.ImageField(
        upload_to='birthday_photos/',
        blank=True,
        null=True
    )

    background_photo = models.ImageField(
        upload_to='birthday_backgrounds/',
        blank=True,
        null=True
    )

    language = models.CharField(
        max_length=2,
        choices=LANGUAGE_CHOICES,
        default='en'
    )

    theme = models.CharField(
        max_length=20,
        choices=THEME_CHOICES,
        default='romantic'
    )

    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"Birthday Wish for {self.recipient_name}"


class BirthdayWishPhoto(models.Model):

    wish = models.ForeignKey(
        BirthdayWish,
        on_delete=models.CASCADE,
        related_name='photos'
    )

    photo = models.ImageField(
        upload_to='birthday_photos/'
    )

    note = models.TextField(
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Photo for {self.wish.recipient_name}"


class BirthdayWishVideo(models.Model):

    wish = models.ForeignKey(
        BirthdayWish,
        on_delete=models.CASCADE,
        related_name='videos'
    )

    video = models.FileField(
        upload_to='birthday_videos/'
    )

    note = models.TextField(
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Video for {self.wish.recipient_name}"


class BirthdayWishMessage(models.Model):

    wish = models.ForeignKey(
        BirthdayWish,
        on_delete=models.CASCADE,
        related_name='messages'
    )

    message = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Message for {self.wish.recipient_name}"
