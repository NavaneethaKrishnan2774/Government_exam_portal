from rest_framework import serializers
from .models import ExamCategory, Exam


class ExamCategorySerializer(serializers.ModelSerializer):

    class Meta:
        model = ExamCategory
        fields = "__all__"


class ExamSerializer(serializers.ModelSerializer):

    category_name = serializers.CharField(
        source='category.name',
        read_only=True
    )

    class Meta:
        model = Exam
        fields = "__all__"