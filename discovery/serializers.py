from rest_framework import serializers
from posts.models import Post
from posts.serializers import PostSerializer
from django.contrib.auth import get_user_model

User = get_user_model()


class UserSearchSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'profile_picture', 'bio', 'location']
