from rest_framework import serializers
from .models import Cutoff


class CutoffSerializer(serializers.ModelSerializer):

    class Meta:
        model = Cutoff
        fields = "__all__"