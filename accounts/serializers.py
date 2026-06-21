from rest_framework import serializers
from .models import User


class RegisterSerializer(serializers.ModelSerializer):

    password = serializers.CharField(
        write_only=True
    )

    class Meta:
        model = User
        fields = [
            'id',
            'name',
            'mobile',
            'password'
        ]

    def create(self, validated_data):

        user = User.objects.create_user(
            mobile=validated_data['mobile'],
            name=validated_data['name'],
            password=validated_data['password']
        )

        return user