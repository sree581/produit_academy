from django.db import models
from django.contrib.auth.models import AbstractUser

# We will create a custom user model that we can extend later.
# This is a best practice in Django.
class CustomUser(AbstractUser):
    # This class is a placeholder for now, but it allows us to add
    # fields like `phone_number` or `date_of_birth` later if needed.
    pass

# This model will hold the subscription level for each user.
# Using a separate profile model is a common and flexible approach.
class UserProfile(models.Model):
    SUBSCRIPTION_CHOICES = (
        ('free', 'Free'),
        ('paid', 'Paid'),
        ('premium', 'Premium'),
    )

    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE)
    subscription_level = models.CharField(
        max_length=10,
        choices=SUBSCRIPTION_CHOICES,
        default='free',
    )
    # You can add more fields to this profile as needed, e.g.,
    # profile_picture = models.ImageField(upload_to='profile_pics/', blank=True)

    def __str__(self):
        return self.user.username
