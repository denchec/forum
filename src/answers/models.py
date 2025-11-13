from django.db import models
from users.models import User
from questions.models import Question


class Answer(models.Model):
    text = models.CharField(max_length=500, blank=False)
    question = models.ForeignKey(
        Question, on_delete=models.CASCADE, null=True, blank=True
    )
    user = models.ForeignKey(
        User, on_delete=models.CASCADE, null=True, blank=True
        )
    created_at = models.DateTimeField(
        auto_now_add=True, db_index=True, null=True
    )

    def __str__(self):
        return self.text
