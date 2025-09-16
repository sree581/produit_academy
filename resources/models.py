from django.db import models

class Resource(models.Model):
    SUBSCRIPTION_CHOICES = (
        ('free', 'Free'),
        ('paid', 'Paid'),
        ('premium', 'Premium'),
    )

    title = models.CharField(max_length=200)
    description = models.TextField()
    file = models.FileField(upload_to='resources/')
    subscription_level = models.CharField(max_length=10, choices=SUBSCRIPTION_CHOICES, default='free')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
