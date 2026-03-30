from django.urls import path
from .views import *

urlpatterns = [
    path('like/<int:post_id>/', LikePostView.as_view()),
    path('unlike/<int:post_id>/', UnlikePostView.as_view()),
    path('comment/<int:post_id>/', CommentView.as_view()),
    path('save/<int:post_id>/', SavePostView.as_view()),
    path('share/<int:post_id>/', SharePostView.as_view()),
]
