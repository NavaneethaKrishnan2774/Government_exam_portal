from django.urls import path

from .views import (
    SyllabusListView
)

urlpatterns = [

    path(
        '<int:exam_id>/',
        SyllabusListView.as_view()
    ),
]