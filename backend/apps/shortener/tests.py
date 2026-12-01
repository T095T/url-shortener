from django.contrib.auth import get_user_model
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from .models import ShortenedURL

User = get_user_model()


class ShortenedURLOwnershipTests(APITestCase):
    def setUp(self):
        self.owner = User.objects.create_user(
            username="owner", email="owner@example.com", password="test-password"
        )
        self.other_user = User.objects.create_user(
            username="other", email="other@example.com", password="test-password"
        )
        self.link = ShortenedURL.objects.create(
            original_url="https://example.com",
            short_code="owned01",
            user=self.owner,
        )
        self.url = reverse("shortenedurl-detail", kwargs={"pk": self.link.pk})

    def test_owner_can_view_link(self):
        self.client.force_authenticate(user=self.owner)

        response = self.client.get(self.url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["id"], self.link.pk)

    def test_other_user_cannot_view_link(self):
        self.client.force_authenticate(user=self.other_user)

        response = self.client.get(self.url)

        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_other_user_cannot_update_link(self):
        self.client.force_authenticate(user=self.other_user)

        response = self.client.patch(self.url, {"is_active": False}, format="json")

        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
        # The status alone doesn't prove the row was left unchanged.
        self.link.refresh_from_db()
        self.assertTrue(self.link.is_active)

    def test_other_user_cannot_delete_link(self):
        self.client.force_authenticate(user=self.other_user)

        response = self.client.delete(self.url)

        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
        self.assertTrue(ShortenedURL.objects.filter(pk=self.link.pk).exists())
