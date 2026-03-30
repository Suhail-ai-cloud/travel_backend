from rest_framework import generics, permissions
from rest_framework.response import Response
from .models import Like, Comment, SavedPost
from posts.models import Post
from .serializers import CommentSerializer


class LikePostView(generics.GenericAPIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, post_id):
        post = Post.objects.get(id=post_id)
        Like.objects.get_or_create(user=request.user, post=post)

        post.user.reputation += 1
        post.user.save()

        return Response({"detail": "Post liked"})


class UnlikePostView(generics.GenericAPIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, post_id):
        post = Post.objects.get(id=post_id)
        Like.objects.filter(user=request.user, post=post).delete()

        post.user.reputation -= 1
        post.user.save()

        return Response({"detail": "Post unliked"})


class CommentView(generics.CreateAPIView):
    serializer_class = CommentSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        post_id = self.kwargs['post_id']
        serializer.save(user=self.request.user, post_id=post_id)


class SavePostView(generics.GenericAPIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, post_id):
        post = Post.objects.get(id=post_id)
        SavedPost.objects.get_or_create(user=request.user, post=post)
        return Response({"detail": "Post saved"})


class SharePostView(generics.GenericAPIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, post_id):
        post = Post.objects.get(id=post_id)
        post.shares_count += 1
        post.save()
        return Response({"detail": "Post shared"})
