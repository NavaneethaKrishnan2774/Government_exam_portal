from django.urls import path

from .views import (
    ApplyExamView,
    MyApplicationsView,
    UpdateApplicationStatusView,
    ActivityView
)

urlpatterns = [

    path(
        'apply/',
        ApplyExamView.as_view()
    ),

    path(
        'my/',
        MyApplicationsView.as_view()
    ),

    path(
        '<int:pk>/status/',
        UpdateApplicationStatusView.as_view()
    ),

    path(
        'activity/',
        ActivityView.as_view()
    ),
]