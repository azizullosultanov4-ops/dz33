from rest_framework import generics, status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, IsAuthenticatedOrReadOnly
from .models import Post
from .serializers import PostSerializer
from .permissions import IsAuthorOrReadOnly, IsAuthorOrAdmin, IsModeratorOrAdmin

class PostListCreateView(generics.ListCreateAPIView):
    serializer_class = PostSerializer

    def get_queryset(self):
        if self.request.user.is_anonymous:
            return Post.objects.filter(is_published=True)
        return Post.objects.all()

    def get_permissions(self):
        if self.request.method == 'POST':
            return [IsAuthenticated()]
        return [IsAuthenticatedOrReadOnly()]

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)
class PostDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Post.objects.all()
    serializer_class = PostSerializer

    def get_permissions(self):
        if self.request.method in ['PATCH', 'PUT']:
            return [IsAuthorOrReadOnly()]
        if self.request.method == 'DELETE':
            return [IsAuthorOrAdmin()]
        return [IsAuthenticatedOrReadOnly()]

class PostPublishView(APIView):
    permission_classes = [IsModeratorOrAdmin]

    def post(self, request, pk):
        try:
            post = Post.objects.get(pk=pk)
            post.is_published = True
            post.save()
            return Response({'status': 'post published'}, status=status.HTTP_200_OK)
        except Post.DoesNotExist:
            return Response({'error': 'Post not found'}, status=status.HTTP_404_NOT_FOUND)