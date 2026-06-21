from django.urls import path
from .views import PreviousPaperListView

urlpatterns = [

    path(
        '<int:exam_id>/',
        PreviousPaperListView.as_view()
    ),
]