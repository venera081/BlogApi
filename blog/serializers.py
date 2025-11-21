from rest_framework import serializers
from .models import Post, Comment

class PostListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Post
        fields = 'id author title created_at'.split()
        read_only_fields=['author']

class PostDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Post
        fields = '__all__'
        read_only_fields=['author']

class CommentListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = ['body']

class PostValidationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Post
        fields = 'title body is_published author'.split()
        read_only_fields = ['author']
    