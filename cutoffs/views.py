from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from .models import Cutoff
from .serializers import CutoffSerializer


class CutoffListView(generics.ListAPIView):

    serializer_class = CutoffSerializer

    permission_classes = [IsAuthenticated]

    def get_queryset(self):

        exam_id = self.kwargs.get("exam_id")

        return Cutoff.objects.filter(
            exam_id=exam_id
        ).order_by("-year")