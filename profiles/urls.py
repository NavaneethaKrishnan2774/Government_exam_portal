from django.urls import path

from .views import (
    UserProfileCreateView,
    UserProfileDetailView
)

urlpatterns = [

    path(
        'create/',
        UserProfileCreateView.as_view(),
        name='profile-create'
    ),

    path(
        'me/',
        UserProfileDetailView.as_view(),
        name='profile-detail'
    ),
]