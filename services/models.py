
from django.conf import settings
from django.db import models


class Provider(models.Model):

    CATEGORY_CHOICES = [
        ('plumber', 'Plumber'),
        ('electrician', 'Electrician'),
        ('mechanic', 'Mechanic'),
        ('tailor', 'Tailor'),
        ('delivery', 'Delivery'),
        ('other', 'Other'),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='service_providers'
    )

    name = models.CharField(max_length=150)
    category = models.CharField(
        max_length=20,
        choices=CATEGORY_CHOICES
    )
    town = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    description = models.TextField()

    def __str__(self):
        return f"{self.name} - {self.category}"


class Review(models.Model):

    provider = models.ForeignKey(
        Provider,
        on_delete=models.CASCADE,
        related_name='reviews'
    )

    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='service_reviews'
    )

    rating = models.IntegerField(
        choices=[(i, i) for i in range(1, 6)]
    )
    comment = models.TextField()

    def __str__(self):
        return f"{self.rating}/5 - {self.provider.name}"
