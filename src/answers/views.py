from django.shortcuts import render, redirect
from django.views import View
from questions.models import Question
from answers.models import Answer


class AnswerCreateView(View):
    def get(self, request, pk):
        question = Question.objects.get(pk=pk)
        return render(request, "answers/create.html", {"question": question})

    def post(self, request, pk):
        question = Question.objects.get(pk=pk)
        text = request.POST.get("text")
        Answer.objects.create(
            text=text,
            question=question,
            user=request.user,
        )
        return redirect("questions:detail", pk=question.pk)


class AnswerDeleteView(View):
    def post(self, request, pk):
        answer = Answer.objects.get(pk=pk)
        answer.delete()
        return redirect("questions:detail", pk=answer.question.pk)
