from django.conf import settings
from django.db import models


class HelpPost(models.Model):
    KIND_CHOICES = [("request", "Request"), ("offer", "Offer")]
    CATEGORY_CHOICES = [
        ("elderly", "Elderly support"),
        ("emergency", "Emergency"),
        ("volunteering", "Volunteering"),
        ("donation", "Donation"),
        ("other", "Other"),
    ]

    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    kind = models.CharField(max_length=10, choices=KIND_CHOICES)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    title = models.CharField(max_length=200)
    description = models.TextField()
    town = models.CharField(max_length=100)
    is_closed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class Announcement(models.Model):
    KIND_CHOICES = [
        ("event", "Event"),
        ("meeting", "Meeting"),
        ("alert", "Alert"),
        ("notice", "Notice"),
    ]

    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    body = models.TextField()
    kind = models.CharField(max_length=10, choices=KIND_CHOICES)
    town = models.CharField(max_length=100)
    event_date = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
