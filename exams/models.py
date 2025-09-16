from django.db import models
from django.contrib.auth.models import AbstractUser

class Branch(models.Model):
    name = models.CharField(max_length=100, unique=True)
    def __str__(self):
        return self.name

class CustomUser(AbstractUser):
    # This field links a user to a branch.
    # It can be empty for admins or other user types without a branch.
    branch = models.ForeignKey(Branch, on_delete=models.SET_NULL, null=True, blank=True)

    # You can add other custom fields here if needed.
    # For now, we'll keep it simple.

    def __str__(self):
        return self.email

class UserProfile(models.Model):
    SUBSCRIPTION_LEVEL_CHOICES = [
        ('free', 'Free'),
        ('paid', 'Paid'),
        ('premium', 'Premium'),
    ]
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE)
    subscription_level = models.CharField(
        max_length=10,
        choices=SUBSCRIPTION_LEVEL_CHOICES,
        default='free'
    )
    def __str__(self):
        return self.user.email
