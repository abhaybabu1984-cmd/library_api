from rest_framework import viewsets
from .models import Author,Book
from .serializer import AuthorSerializer,BookSerializer
from rest_framework.permissions import IsAuthenticatedOrReadOnly
# Create your views here.
class AuthorViewSet(viewsets.ModelViewSet):
    queryset=Author.objects.all()
    serializer_class=AuthorSerializer
    permission_classes=[IsAuthenticatedOrReadOnly]

class BookViewSet(viewsets.ModelViewSet):
    queryset=Book.objects.all()
    serializer_class=BookSerializer
    permission_classes=[IsAuthenticatedOrReadOnly]

    