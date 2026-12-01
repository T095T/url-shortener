from django.urls import path
from .views import ShortenedURLListCreateView, ShortenedURLDetailView

urlpatterns = [
    path("urls/", ShortenedURLListCreateView.as_view(), name="shortenedurl-list-create"),
    path("urls/<int:pk>/", ShortenedURLDetailView.as_view(), name="shortenedurl-detail"),
]