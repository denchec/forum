from django.views import View
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from rest_framework import viewsets
from users.serializers import UserSerializer
from users.models import User
from django.contrib.auth.mixins import LoginRequiredMixin


class UserViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    lookup_field = "public_id"

    def filter_queryset(self, queryset):
        if self.request.user.is_superuser:
            return super().filter_queryset(queryset)

        return (
            super()
            .filter_queryset(queryset)
            .filter(public_id=self.request.user.public_id)
        )


class AuthView(View):
    template_name = "users/login.html"

    def get(self, request):
        """Отображение формы логина"""
        return render(request, self.template_name)

    def post(self, request):
        """Обработка логина"""
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect("questions:list")
        return render(
            request,
            self.template_name,
            {"error": "Неверный username или пароль"},
        )


class RegisterView(View):
    template_name = "users/register.html"

    def get(self, request):
        return render(request, self.template_name)

    def check_user_exists(self, request, username, email):
        if User.objects.filter(username=username).exists():
            return render(
                request,
                self.template_name,
                {"error": "Пользователь с таким username уже существует."},
            )
        if User.objects.filter(email=email).exists():
            return render(
                request,
                self.template_name,
                {"error": "Пользователь с таким email уже существует."},
            )
        return None

    def post(self, request):
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")

        user_exists = self.check_user_exists(request, username, email)
        if user_exists:
            return user_exists

        User.objects.create_user(
            username=username,
            email=email,
            password=password,
        )

        auth_user = authenticate(request, username=username, password=password)
        if auth_user is not None:
            login(request, auth_user)
            return redirect("questions:list")
        else:
            messages.warning(
                request,
                "Не удалось автоматически войти. Пожалуйста, авторизуйтесь вручную.",
            )

        return redirect("login")


class DashboardView(LoginRequiredMixin, View):
    template_name = "users/dashboard.html"

    def get(self, request):
        return render(request, self.template_name, {"user": request.user})


class LogoutView(View):
    def post(self, request):
        logout(request)
        return redirect("login")

    def get(self, request):
        logout(request)
        return redirect("login")
