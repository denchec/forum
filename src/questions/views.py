from django.shortcuts import render, redirect
from django.views import View
from questions.models import Question
from answers.models import Answer


class QuestionListView(View):
    def get(self, request):
        questions = Question.objects.all()

        return render(request, "questions/list.html", {"questions": questions})


class QuestionDetailView(View):
    def get(self, request, pk):
        question = Question.objects.get(pk=pk)
        answers = Answer.objects.filter(question=question)
        return render(
            request,
            "questions/detail.html",
            {"question": question, "answers": answers},
        )


class QuestionCreateView(View):
    def get(self, request):
        return render(request, "questions/create.html")

    def post(self, request):
        title = request.POST.get("title")
        text = request.POST.get("text")

        question = Question.objects.create(
            title=title,
            text=text,
            user=request.user,
        )

        return redirect("questions:detail", pk=question.pk)


class QuestionDeleteView(View):
    def post(self, request, pk):
        question = Question.objects.get(pk=pk)
        question.delete()
        return redirect("questions:list")
