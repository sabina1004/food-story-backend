from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    email = models.EmailField(unique=True, blank=False)
    bio = models.TextField(
        max_length=500,
        blank=True
    )
    profile_image = models.ImageField(
        upload_to="user_profiles/",
        blank=True,
        null=True
    )
    birth_date = models.DateField(
        blank=True,
        null=True
    )
    location = models.CharField(
        max_length=100,
        blank=True
    )
    def __str__(self):
        return self.username

    
