from rest_framework.viewsets import ModelViewSet

from .serializers import *


class AuthorViewSet(ModelViewSet):
    # queryset = Author.objects.all()
    # serializer_class = AuthorSerializer
    #
    def get_queryset(self):
        if self.kwargs.get('pk'):
            return Author.objects.all().prefetch_related('book_set')
        return Author.objects.all()

    def get_serializer_class(self):
        if self.kwargs.get('pk'):
            return AuthorSerializerForDetail
        return AuthorSerializer


class BookViewSet(ModelViewSet):
    queryset = Book.objects.all().prefetch_related('author')
    serializer_class = BookSerializer