from rest_framework import serializers
from .models import (
    UserApplication,
    ActivityLog
)


class UserApplicationSerializer(
    serializers.ModelSerializer
):

    exam_name = serializers.CharField(
        source='exam.job_title',
        read_only=True
    )

    class Meta:
        model = UserApplication
        fields = "__all__"


class ActivityLogSerializer(
    serializers.ModelSerializer
):

    class Meta:
        model = ActivityLog
        fields = "__all__"