from rest_framework import serializers

from .models import Author, Book


class AuthorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Author
        fields = '__all__'



class BookSerializerForAuthor(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = ['id','name','description','price']


class AuthorSerializerForDetail(serializers.ModelSerializer):
    books=BookSerializerForAuthor(source='book_set',read_only=True,many=True)
    class Meta:
        model = Author
        fields = '__all__'

class BookSerializer(serializers.ModelSerializer):
    # author_name=serializers.CharField(source='author.name')
    authors=AuthorSerializer(source='author',many=True)
    class Meta:
        model = Book
        fields = ['id','name','description','price','authors']