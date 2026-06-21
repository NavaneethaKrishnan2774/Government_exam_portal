from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from .models import (
    PreparationRoadmap
)

from .serializers import (
    PreparationRoadmapSerializer
)


class RoadmapDetailView(
    generics.RetrieveAPIView
):

    serializer_class = (
        PreparationRoadmapSerializer
    )

    permission_classes = [
        IsAuthenticated
    ]

    lookup_field = "exam_id"

    queryset = (
        PreparationRoadmap.objects.all()
    )