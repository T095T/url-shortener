from django.conf import settings
from django.core.validators import URLValidator
from django.db import models
from django.utils import timezone

# Create your models here.

class ShortenedURL(models.Model):
    original_url = models.URLField(max_length=2048, validators = [URLValidator(schemes = ["http","https"])])
    short_code = models.CharField(max_length=15,unique=True)
    expires_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE,related_name="shortened_urls")

    def __str__(self):
        return self.short_code

    @property
    def is_expired(self):
        return self.expires_at is not None and self.expires_at < timezone.now()
