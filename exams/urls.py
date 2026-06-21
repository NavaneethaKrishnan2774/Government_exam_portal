from django.urls import path

from .views import (
    ApproveExamView,
    CategoryListView,
    ExamListView,
    ExamDetailView,
    ExamCreateView,
    PendingExamListView,
    RecommendationView,
    RejectExamView
)

urlpatterns = [

    path(
        'categories/',
        CategoryListView.as_view(),
        name='categories'
    ),

    path(
        '',
        ExamListView.as_view(),
        name='exam-list'
    ),

    path(
        '<int:pk>/',
        ExamDetailView.as_view(),
        name='exam-detail'
    ),

    path(
        'create/',
        ExamCreateView.as_view(),
        name='exam-create'
    ),

    path(
    'pending/',
    PendingExamListView.as_view()
),

path(
    '<int:pk>/approve/',
    ApproveExamView.as_view()
),

path(
    '<int:pk>/reject/',
    RejectExamView.as_view()
),
path(
    'recommendations/',
    RecommendationView.as_view(),
    name='recommendations'
),
]