from django.shortcuts import render
from django.http import HttpResponse
from .serializers import ShortenedURLCreateSerializer,ShortenedURLSerializer,ShortenedURLUpdateSerializer
from rest_framework import generics
from .models import ShortenedURL
from django.shortcuts import redirect
from rest_framework.permissions import AllowAny, IsAuthenticated
from django.views.decorators.http import require_safe
# Create your views here.

class ShortenedURLListCreateView(generics.ListCreateAPIView):
    serializer_class= ShortenedURLCreateSerializer
    permission_classes = [IsAuthenticated]

    def get_serializer_class(self):
        if self.request.method == "POST":
            return ShortenedURLCreateSerializer
        return ShortenedURLSerializer

    def get_queryset(self):
        return ShortenedURL.objects.filter(user=self.request.user).order_by('-created_at')
    


class ShortenedURLDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = ShortenedURLSerializer
    permission_classes = [IsAuthenticated]
    http_method_names = ["get", "patch", "delete","head", "options"]

    def get_queryset(self):
        return ShortenedURL.objects.filter(user=self.request.user)

    def get_serializer_class(self):
        if self.request.method == "PATCH":
            return ShortenedURLUpdateSerializer
        return ShortenedURLSerializer


@require_safe
def redirect_short_url(request,short_code):
    link = ShortenedURL.objects.filter(short_code=short_code).first()
    if link and link.is_active and not link.is_expired:
        return redirect(link.original_url)
    return HttpResponse("Link not found or inactive", status=404)