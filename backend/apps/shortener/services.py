import secrets
import string

from django.db import IntegrityError, transaction

from .models import ShortenedURL

SHORT_CODE_ALPHABET = string.ascii_letters + string.digits
SHORT_CODE_LENGTH = 7
MAX_GENERATION_ATTEMPTS = 5


class ShortCodeTaken(Exception):
    """The requested custom short code already exists."""


class ShortCodeGenerationError(Exception):
    """No unused short code was found within the attempt limit."""


def generate_short_code():
    return "".join(
        secrets.choice(SHORT_CODE_ALPHABET) for _ in range(SHORT_CODE_LENGTH)
    )


def _try_create(short_code, **fields):
    """Insert a link. Return None if the short code is already in use."""
    try:
        # atomic() rolls back a failed insert, so an outer transaction
        # stays usable for the queries that follow.
        with transaction.atomic():
            return ShortenedURL.objects.create(short_code=short_code, **fields)
    except IntegrityError:
        if ShortenedURL.objects.filter(short_code=short_code).exists():
            return None
        # Some other constraint failed, so don't hide it.
        raise


def create_short_url(*, user, original_url, expires_at=None, short_code=None):
    fields = {
        "user": user,
        "original_url": original_url,
        "expires_at": expires_at,
    }

    if short_code:
        link = _try_create(short_code, **fields)
        if link is None:
            raise ShortCodeTaken(short_code)
        return link

    for _ in range(MAX_GENERATION_ATTEMPTS):
        link = _try_create(generate_short_code(), **fields)
        if link is not None:
            return link

    raise ShortCodeGenerationError(
        f"No unused short code after {MAX_GENERATION_ATTEMPTS} attempts."
    )
