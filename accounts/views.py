from rest_framework import generics
from .models import User
from .serializers import RegisterSerializer
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status
from django.contrib.auth import authenticate

from rest_framework_simplejwt.tokens import RefreshToken
class RegisterView(generics.CreateAPIView):

    queryset = User.objects.all()

    serializer_class = RegisterSerializer

class LoginView(APIView):

    def post(self, request):

        mobile = request.data.get('mobile')

        password = request.data.get('password')

        user = authenticate(
            mobile=mobile,
            password=password
        )

        if user:

            refresh = RefreshToken.for_user(user)

            return Response({
                'refresh': str(refresh),
                'access': str(refresh.access_token),
                'name': user.name,
                'mobile': user.mobile
            })

        return Response(
            {
                'error': 'Invalid Credentials'
            },
            status=status.HTTP_401_UNAUTHORIZED
        )