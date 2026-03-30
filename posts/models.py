from django.db import models
from django.conf import settings


class Post(models.Model):
    PRIVACY_CHOICES = (
        ('public', 'Public'),
        ('private', 'Private'),
    )

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='posts')
    place_name = models.CharField(max_length=255)
    description = models.TextField()
    travel_date = models.DateField()
    expense_amount = models.DecimalField(max_digits=10, decimal_places=2)

    latitude = models.FloatField()
    longitude = models.FloatField()

    privacy = models.CharField(max_length=10, choices=PRIVACY_CHOICES, default='public')

    views_count = models.PositiveIntegerField(default=0)
    shares_count = models.PositiveIntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.place_name}"


class PostImage(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='post_images/')


class ReportPost(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    reason = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
