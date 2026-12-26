from django.contrib.auth import get_user_model
from django.db.models import Avg
from django.test import TestCase

from .models import Provider, Review


User = get_user_model()


class ProviderTests(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username="provideruser",
            password="testpass123"
        )

    def test_create_provider(self):
        provider = Provider.objects.create(
            user=self.user,
            name="John Plumbing Services",
            category="plumber",
            town="Douala",
            phone="670000000",
            description="Plumbing and pipe repairs."
        )

        self.assertEqual(provider.name, "John Plumbing Services")
        self.assertEqual(provider.user, self.user)
        self.assertEqual(provider.category, "plumber")

    def test_provider_average_rating(self):
        provider = Provider.objects.create(
            user=self.user,
            name="John Plumbing Services",
            category="plumber",
            town="Douala",
            phone="670000000",
            description="Plumbing and pipe repairs."
        )

        Review.objects.create(
            provider=provider,
            author=self.user,
            rating=5,
            comment="Excellent service."
        )

        Review.objects.create(
            provider=provider,
            author=self.user,
            rating=3,
            comment="Good service."
        )

        provider = Provider.objects.annotate(
            average_rating=Avg("reviews__rating")
        ).get(pk=provider.pk)

        self.assertEqual(provider.average_rating, 4.0)
