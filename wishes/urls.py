
from django.urls import path
from . import views

urlpatterns = [
    path('', views.create_wish, name='create_wish'),

    path(
        'success/<uuid:wish_id>/',
        views.wish_success,
        name='wish_success'
    ),

    path(
        'wish/<uuid:wish_id>/',
        views.wish_detail,
        name='wish_detail'
    ),
]
