from rest_framework import serializers

from .models import (
    PreparationRoadmap
)


class PreparationRoadmapSerializer(
    serializers.ModelSerializer
):

    class Meta:
        model = PreparationRoadmap
        fields = "__all__"