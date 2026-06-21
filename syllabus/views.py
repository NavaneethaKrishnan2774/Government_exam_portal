from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from .models import Syllabus
from .serializers import (
    SyllabusSerializer
)


class SyllabusListView(
    generics.ListAPIView
):

    serializer_class = (
        SyllabusSerializer
    )

    permission_classes = [
        IsAuthenticated
    ]

    def get_queryset(self):

        exam_id = self.kwargs.get(
            "exam_id"
        )

        return Syllabus.objects.filter(
            exam_id=exam_id
        )