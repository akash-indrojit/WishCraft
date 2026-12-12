
from django.contrib import admin
from django.utils.html import format_html
from .models import (
    BirthdayWish,
    BirthdayWishPhoto,
    BirthdayWishVideo,
    BirthdayWishMessage,
)


class BirthdayWishPhotoInline(admin.TabularInline):
    model = BirthdayWishPhoto
    extra = 0
    fields = ('photo', 'photo_preview', 'note', 'created_at')
    readonly_fields = ('photo_preview', 'created_at')

    @admin.display(description='Photo Preview')
    def photo_preview(self, obj):
        if obj and obj.photo:
            return format_html(
                '<img src="{}" style="height:90px;width:110px;'
                'object-fit:cover;border-radius:8px;" />',
                obj.photo.url
            )
        return 'No Photo'


class BirthdayWishVideoInline(admin.TabularInline):
    model = BirthdayWishVideo
    extra = 0
    fields = ('video', 'video_link', 'note', 'created_at')
    readonly_fields = ('video_link', 'created_at')

    @admin.display(description='Video')
    def video_link(self, obj):
        if obj and obj.video:
            return format_html(
                '<a href="{}" target="_blank">Open Video</a>',
                obj.video.url
            )
        return 'No Video'


class BirthdayWishMessageInline(admin.TabularInline):
    model = BirthdayWishMessage
    extra = 0
    fields = ('message', 'created_at')
    readonly_fields = ('created_at',)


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
        'message',
    )

    readonly_fields = (
        'id',
        'created_at',
        'photo_preview',
        'background_photo_preview',
    )

    fields = (
        'id',
        'recipient_name',
        'sender_name',
        'title',
        'message',
        'photo',
        'photo_preview',
        'background_photo',
        'background_photo_preview',
        'language',
        'theme',
        'created_at',
        'is_active',
    )

    inlines = [
        BirthdayWishPhotoInline,
        BirthdayWishVideoInline,
        BirthdayWishMessageInline,
    ]

    @admin.display(description='Birthday Photo Preview')
    def photo_preview(self, obj):
        if obj and obj.photo:
            return format_html(
                '<img src="{}" style="max-height:180px;'
                'max-width:250px;border-radius:10px;" />',
                obj.photo.url
            )
        return 'No Birthday Photo'

    @admin.display(description='Background Photo Preview')
    def background_photo_preview(self, obj):
        if obj and obj.background_photo:
            return format_html(
                '<img src="{}" style="max-height:180px;'
                'max-width:250px;border-radius:10px;" />',
                obj.background_photo.url
            )
        return 'No Background Photo'
