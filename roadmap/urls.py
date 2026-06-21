from django.urls import path

from .views import (
    RoadmapDetailView
)

urlpatterns = [

    path(
        '<int:exam_id>/',
        RoadmapDetailView.as_view()
    ),
]