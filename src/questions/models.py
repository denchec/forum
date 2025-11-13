from django.db import models
from users.models import User


class Question(models.Model):
    title = models.CharField(max_length=200, blank=False)
    text = models.CharField(max_length=500, blank=False)
    created_at = models.DateTimeField(
        auto_now_add=True, db_index=True, null=True
        )
    user = models.ForeignKey(
        User, on_delete=models.CASCADE, null=True, blank=True
    )

    def __str__(self):
        return self.title
