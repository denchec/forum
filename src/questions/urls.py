from django.urls import path
from questions.views import (
    QuestionListView,
    QuestionDetailView,
    QuestionCreateView,
    QuestionDeleteView,
)

app_name = "questions"

urlpatterns = [
    path("", QuestionListView.as_view(), name="list"),
    path("<int:pk>/", QuestionDetailView.as_view(), name="detail"),
    path("create/", QuestionCreateView.as_view(), name="create"),
    path("<int:pk>/delete/", QuestionDeleteView.as_view(), name="delete"),
]
