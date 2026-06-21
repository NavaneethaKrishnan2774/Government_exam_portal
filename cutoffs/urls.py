from django.urls import path

from .views import CutoffListView

urlpatterns = [

    path(
        '<int:exam_id>/',
        CutoffListView.as_view(),
        name='cutoff-list'
    ),
]