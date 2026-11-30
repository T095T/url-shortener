from django.core.validators import URLValidator
from django.utils import timezone
from rest_framework import serializers
from rest_framework.validators import UniqueValidator

from .models import ShortenedURL
from .services import ShortCodeTaken, create_short_url

RESERVED_SHORT_CODES = {"admin", "api", "static", "media"}
SHORT_CODE_TAKEN_MESSAGE = "This short code is already taken."


def validate_future_datetime(value):
    if value is not None and value <= timezone.now():
        raise serializers.ValidationError("Expiry must be in the future.")


class ShortenedURLSerializer(serializers.ModelSerializer):
    """Output only: how a link is represented in API responses."""

    class Meta:
        model = ShortenedURL
        fields = [
            "id",
            "original_url",
            "short_code",
            "expires_at",
            "created_at",
            "updated_at",
            "is_active",
            "user",
        ]
        read_only_fields = fields


class ShortenedURLCreateSerializer(serializers.Serializer):
    original_url = serializers.URLField(
        max_length=2048,
        validators=[URLValidator(schemes=["http", "https"])],
    )
    expires_at = serializers.DateTimeField(
        required=False,
        allow_null=True,
        validators=[validate_future_datetime],
    )
    short_code = serializers.RegexField(
        r"^[A-Za-z0-9_-]+\Z",
        required=False,
        min_length=4,
        max_length=15,
        validators=[
            UniqueValidator(
                queryset=ShortenedURL.objects.all(),
                message=SHORT_CODE_TAKEN_MESSAGE,
            )
        ],
    )

    def validate_short_code(self, value):
        if value.lower() in RESERVED_SHORT_CODES:
            raise serializers.ValidationError("This short code is reserved.")
        return value

    def create(self, validated_data):
        try:
            return create_short_url(
                user=self.context["request"].user, **validated_data
            )
        except ShortCodeTaken:
            # Another request took the code after validation passed.
            raise serializers.ValidationError(
                {"short_code": [SHORT_CODE_TAKEN_MESSAGE]}
            )

    def to_representation(self, instance):
        return ShortenedURLSerializer(instance, context=self.context).data


class ShortenedURLUpdateSerializer(serializers.Serializer):
    expires_at = serializers.DateTimeField(
        required=False,
        allow_null=True,
        validators=[validate_future_datetime],
    )
    is_active = serializers.BooleanField(required=False)

    def update(self, instance, validated_data):
        instance.expires_at = validated_data.get("expires_at", instance.expires_at)
        instance.is_active = validated_data.get("is_active", instance.is_active)
        instance.save()
        return instance

    def to_representation(self, instance):
        return ShortenedURLSerializer(instance, context=self.context).data
