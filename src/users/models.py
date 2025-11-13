from django.db import models
from src.models import PublicModel
from django.contrib.auth.models import AbstractUser


class User(AbstractUser, PublicModel):
    username = models.CharField(max_length=150, blank=False, unique=True)
    email = models.EmailField(unique=True, blank=False)

    def __str__(self):
        return f"{self.username} {self.email}"
