from django.shortcuts import render
from rest_framework import generics
from django.contrib.auth.models import User
from .serializer import RegisterSerializer
from rest_framework.authtoken.models import Token
from django.contrib.auth import authenticate
from rest_framework.views import APIView
from rest_framework.response import Response
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
# Create your views here.


#Register view
class RegisterView(generics.CreateAPIView):
    queryset=User.objects.all()
    serializer_class=RegisterSerializer



login_schema = openapi.Schema(
    type=openapi.TYPE_OBJECT,
    required=['username', 'password'],
    properties={
        'username': openapi.Schema(type=openapi.TYPE_STRING),
        'password': openapi.Schema(type=openapi.TYPE_STRING),
    },
)

class LoginView(APIView):
    @swagger_auto_schema(request_body=login_schema)
    def post(self,request):
        username=request.data.get('username')
        password=request.data.get('password')

        user=authenticate(username=username,password=password)

        if user:
            token,created=Token.objects.get_or_create(user=user)
            return Response({'token':token.key})
        return Response({'error':'Invalid credentials'},status=400)

