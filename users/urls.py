from django.urls import path
from .views import (
    PostListCreateView,
    PostDetailView,
    PostPublishView
)

urlpatterns = [
    path("", PostListCreateView.as_view(), name="post-list"),
    path("<int:pk>/", PostDetailView.as_view(), name="post-detail"),
    path("<int:pk>/publish/", PostPublishView.as_view(), name="post-publish"),
]