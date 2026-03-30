from django.urls import path
from .views import *

urlpatterns = [
    path('feed/', FeedView.as_view()),
    path('search-users/', SearchUsersView.as_view()),
    path('search-places/', SearchPlacesView.as_view()),
    path('trending/', TrendingPlacesView.as_view()),
    path('nearby/', NearbyPostsView.as_view()),
]
