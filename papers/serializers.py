from rest_framework import serializers
from .models import PreviousPaper


class PreviousPaperSerializer(
    serializers.ModelSerializer
):

    class Meta:
        model = PreviousPaper
        fields = "__all__"