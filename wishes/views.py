 
from django.shortcuts import render, redirect, get_object_or_404
from .forms import BirthdayWishForm
from .models import BirthdayWish


def create_wish(request):

    if request.method == 'POST':
        form = BirthdayWishForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():
            wish = form.save()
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
        {'wish': wish}
    )
