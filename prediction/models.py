from django.conf import settings
from django.db import models


# Extra per-user data that the built-in User model doesn't have
class Profile(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='profile'
    )
    avatar = models.ImageField(upload_to='avatars/', blank=True)

    def __str__(self):
        return f'Profile of {self.user.username}'
