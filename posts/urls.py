from django.urls import path
from .views import *

urlpatterns = [
    path('create/', CreatePostView.as_view()),
    path('<int:pk>/', PostDetailView.as_view()),
    path('report/<int:post_id>/', ReportPostView.as_view()),
]
