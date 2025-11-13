from django.urls import path
from answers.views import (
    AnswerCreateView,
    AnswerDeleteView,
)

app_name = "answers"

urlpatterns = [
    path("<int:pk>/create/", AnswerCreateView.as_view(), name="create"),
    path("<int:pk>/delete/", AnswerDeleteView.as_view(), name="delete"),
]
