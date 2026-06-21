from django.urls import path

from .views import (
    DashboardSummaryView,
    UpcomingExamsView
)

urlpatterns = [

    path(
        '',
        DashboardSummaryView.as_view()
    ),

    path(
        'upcoming/',
        UpcomingExamsView.as_view()
    ),
]