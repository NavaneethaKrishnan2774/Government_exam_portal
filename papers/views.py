from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from .models import PreviousPaper
from .serializers import (
    PreviousPaperSerializer
)


class PreviousPaperListView(
    generics.ListAPIView
):

    serializer_class = (
        PreviousPaperSerializer
    )

    permission_classes = [
        IsAuthenticated
    ]

    def get_queryset(self):

        exam_id = self.kwargs.get(
            'exam_id'
        )

        return PreviousPaper.objects.filter(
            exam_id=exam_id
        )