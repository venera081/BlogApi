from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from rest_framework.authtoken.models import Token 
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from .serializers import AuthenticationSerializer, RegistrationSerializer
from rest_framework.views import APIView

    
class RegistrationAPIVew(APIView):
    def post(self, request):
        serializer = RegistrationSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(status=status.HTTP_400_BAD_REQUEST,
                            data=serializer.errors)
        
        username=serializer.validated_data['username']
        password=serializer.validated_data['password']

        user = User.objects.create_user(username=username,
                                         password=password
                                         )
        token, _ = Token.objects.get_or_create(user=user)
        return Response(data={"id": user.id, 
                              "token": token.key}, 
                              status=status.HTTP_201_CREATED 
                              )
        
class AuthenticationAPIView(APIView):
    def post(self, request):
        serializer = AuthenticationSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        user = authenticate(**serializer.validated_data)

        if user is not None:
            token, _ = Token.objects.get_or_create(user=user)
            return Response(data={'token': token.key})
        return Response(status=status.HTTP_401_UNAUTHORIZED)