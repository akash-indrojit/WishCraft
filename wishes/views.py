
from django.shortcuts import render, redirect, get_object_or_404

from .forms import BirthdayWishForm
from .models import (
    BirthdayWish,
    BirthdayWishPhoto,
    BirthdayWishVideo,
    BirthdayWishMessage,
)


def create_wish(request):

    if request.method == 'POST':
        form = BirthdayWishForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():
            wish = form.save()

            # Multiple Photos with Individual Notes
            for field_name in request.FILES:

                if field_name.startswith('photo_'):

                    photo = request.FILES.get(field_name)

                    photo_number = field_name.replace(
                        'photo_', ''
                    )

                    note = request.POST.get(
                        f'photo_note_{photo_number}', ''
                    ).strip()

                    if photo:
                        BirthdayWishPhoto.objects.create(
                            wish=wish,
                            photo=photo,
                            note=note
                        )

            # Multiple Videos with Individual Notes
            for field_name in request.FILES:

                if field_name.startswith('video_'):

                    video = request.FILES.get(field_name)

                    video_number = field_name.replace(
                        'video_', ''
                    )

                    note = request.POST.get(
                        f'video_note_{video_number}', ''
                    ).strip()

                    if video:
                        BirthdayWishVideo.objects.create(
                            wish=wish,
                            video=video,
                            note=note
                        )

            # Optional Special Messages
            extra_messages = request.POST.getlist(
                'extra_messages'
            )

            for message in extra_messages:

                message = message.strip()

                if message:
                    BirthdayWishMessage.objects.create(
                        wish=wish,
                        message=message
                    )

            return redirect(
                'wish_success',
                wish_id=wish.id
            )

    else:
        form = BirthdayWishForm()

    return render(
        request,
        'wishes/create_wish.html',
        {'form': form}
    )


def wish_success(request, wish_id):

    return render(
        request,
        'wishes/wish_success.html',
        {'wish_id': wish_id}
    )


def wish_detail(request, wish_id):

    wish = get_object_or_404(
        BirthdayWish,
        id=wish_id,
        is_active=True
    )

    extra_messages = wish.messages.all()
    photos = wish.photos.all()
    videos = wish.videos.all()

    return render(
        request,
        'wishes/wish_detail.html',
        {
            'wish': wish,
            'extra_messages': extra_messages,
            'photos': photos,
            'videos': videos,
        }
    )
