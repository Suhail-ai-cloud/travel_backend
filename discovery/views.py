from rest_framework import generics, permissions
from django.db.models import Count
from posts.models import Post
from posts.serializers import PostSerializer
from django.contrib.auth import get_user_model
from .serializers import UserSearchSerializer
from math import radians, cos, sin, asin, sqrt

User = get_user_model()


class FeedView(generics.ListAPIView):
    serializer_class = PostSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        following = self.request.user.following.all()
        return Post.objects.filter(user__in=following, privacy='public').order_by('-created_at')


class SearchUsersView(generics.ListAPIView):
    serializer_class = UserSearchSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        query = self.request.query_params.get('q')
        return User.objects.filter(username__icontains=query)


class SearchPlacesView(generics.ListAPIView):
    serializer_class = PostSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        place = self.request.query_params.get('place')
        return Post.objects.filter(place_name__icontains=place, privacy='public')


class TrendingPlacesView(generics.ListAPIView):
    serializer_class = PostSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Post.objects.values('place_name')\
            .annotate(total=Count('id'))\
            .order_by('-total')[:10]


class NearbyPostsView(generics.ListAPIView):
    serializer_class = PostSerializer
    permission_classes = [permissions.IsAuthenticated]

    def haversine(self, lat1, lon1, lat2, lon2):
        # Distance in KM
        R = 6371
        dlat = radians(lat2 - lat1)
        dlon = radians(lon2 - lon1)
        a = sin(dlat/2)**2 + cos(radians(lat1)) * cos(radians(lat2)) * sin(dlon/2)**2
        return 2 * R * asin(sqrt(a))

    def get_queryset(self):
        user_lat = float(self.request.query_params.get('lat'))
        user_lon = float(self.request.query_params.get('lon'))

        posts = Post.objects.filter(privacy='public')
        nearby = []

        for post in posts:
            distance = self.haversine(user_lat, user_lon, post.latitude, post.longitude)
            if distance <= 50:  # 50 KM radius
                nearby.append(post)

        return nearby
