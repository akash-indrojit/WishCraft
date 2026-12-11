from django.shortcuts import render, redirect, get_object_or_404

from .forms import BirthdayWishForm
from .models import BirthdayWish, BirthdayWishMessage


def create_wish(request):

    if request.method == 'POST':
        form = BirthdayWishForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():
            wish = form.save()

            extra_messages = request.POST.getlist('extra_messages')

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

    return render(
        request,
        'wishes/wish_detail.html',
        {
            'wish': wish,
            'extra_messages': wish.messages.all(),
        }
    )
