
from django.contrib import admin
from .models import BirthdayWish


@admin.register(BirthdayWish)
class BirthdayWishAdmin(admin.ModelAdmin):

    list_display = (
        'recipient_name',
        'sender_name',
        'theme',
        'language',
        'created_at',
        'is_active',
    )

    list_filter = ('theme', 'language', 'is_active')

    search_fields = (
        'recipient_name',
        'sender_name',
        'title',
    )

    readonly_fields = ('id', 'created_at')
