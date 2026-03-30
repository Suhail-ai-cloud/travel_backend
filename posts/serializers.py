from rest_framework import serializers
from .models import Post, PostImage


class PostImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = PostImage
        fields = ['id', 'image']


class PostSerializer(serializers.ModelSerializer):
    images = PostImageSerializer(many=True, read_only=True)
    images_upload = serializers.ListField(
        child=serializers.ImageField(),
        write_only=True,
        required=False
    )

    class Meta:
        model = Post
        fields = [
            'id', 'place_name', 'description', 'travel_date',
            'expense_amount', 'latitude', 'longitude', 'privacy',
            'views_count', 'shares_count', 'images', 'images_upload'
        ]

    def create(self, validated_data):
        images = validated_data.pop('images_upload', [])
        post = Post.objects.create(user=self.context['request'].user, **validated_data)

        for image in images:
            PostImage.objects.create(post=post, image=image)

        return post
