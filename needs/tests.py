from django.contrib.auth import get_user_model
from django.test import TestCase

from .models import Need, Reply


User = get_user_model()


class NeedTests(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username="needuser",
            password="testpass123"
        )

    def test_create_need(self):
        need = Need.objects.create(
            author=self.user,
            title="Need a plumber",
            description="I need help repairing a water pipe.",
            town="Douala"
        )

        self.assertEqual(need.title, "Need a plumber")
        self.assertEqual(need.author, self.user)
        self.assertFalse(need.is_fulfilled)

    def test_add_reply_to_need(self):
        need = Need.objects.create(
            author=self.user,
            title="Need a plumber",
            description="Looking for a plumber.",
            town="Douala"
        )

        reply = Reply.objects.create(
            need=need,
            author=self.user,
            message="I can help you."
        )

        self.assertEqual(reply.need, need)
        self.assertEqual(reply.author, self.user)
        self.assertEqual(need.replies.count(), 1)
