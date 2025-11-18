from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient

from .models import AISummary

User = get_user_model()


class AISummaryListViewTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="testuser", password="pass")
        self.client = APIClient()
        self.client.force_authenticate(user=self.user)
        AISummary.objects.create(
            user_id=self.user.id,
            summary="週次要約",
            next_step="次のステップ",
            start_date="2025-01-01",
            end_date="2025-01-07",
            type=AISummary.SummaryTypeChoices.WEEKLY,
            is_read=False,
        )
        AISummary.objects.create(
            user_id=self.user.id,
            summary="月次要約",
            next_step="次のステップ",
            start_date="2025-01-01",
            end_date="2025-01-31",
            type=AISummary.SummaryTypeChoices.MONTHLY,
            is_read=False,
        )
        self.url = reverse("ai-summary-list")

    def test_limit_offset_type_week(self):
        response = self.client.get(self.url, {"limit": 1, "offset": 0, "type": "week"})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["count"], 1)
        self.assertEqual(response.data["results"][0]["summary"], "週次要約")

    def test_limit_offset_type_month(self):
        response = self.client.get(self.url, {"limit": 1, "offset": 0, "type": "month"})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["count"], 1)
        self.assertEqual(response.data["results"][0]["summary"], "月次要約")

    def test_limit_min_value(self):
        response = self.client.get(self.url, {"limit": 0})
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("limit", response.data)

    def test_offset_negative(self):
        response = self.client.get(self.url, {"offset": -1})
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("offset", response.data)

    def test_type_invalid(self):
        response = self.client.get(self.url, {"type": "invalid"})
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("type", response.data)

    def test_unauthenticated(self):
        client = APIClient()
        response = client.get(self.url)
        # DRF + SessionAuthentication の組み合わせだと401/403が返ることがある
        self.assertIn(
            response.status_code, [status.HTTP_401_UNAUTHORIZED, status.HTTP_403_FORBIDDEN]
        )
