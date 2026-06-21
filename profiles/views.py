from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from rest_framework.exceptions import ValidationError

from .models import UserProfile
from .serializers import UserProfileSerializer


class UserProfileCreateView(generics.CreateAPIView):

    serializer_class = UserProfileSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):

        if UserProfile.objects.filter(
            user=self.request.user
        ).exists():

            raise ValidationError({
                "profile": "Profile already exists"
            })

        serializer.save(
            user=self.request.user
        )


class UserProfileDetailView(
    generics.RetrieveUpdateAPIView
):

    serializer_class = UserProfileSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        return UserProfile.objects.get(
            user=self.request.user
        )