import pytest
from django.conf import settings
from django.contrib.auth import get_user_model
from rest_framework.test import APIClient


@pytest.fixture(scope="session", autouse=True)
def _configure_test_database():
    settings.DATABASES["default"] = {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": ":memory:",
        "ATOMIC_REQUESTS": False,
        "AUTOCOMMIT": True,
        "CONN_MAX_AGE": 0,
        "OPTIONS": {},
    }


@pytest.fixture
def api_client() -> APIClient:
    return APIClient()


@pytest.fixture
def create_user(db):
    def _make_user(
        username: str = "user1",
        email: str = "user1@example.com",
        password: str = "pass1234",
        is_superuser: bool = False,
        is_staff: bool = False,
    ):
        User = get_user_model()
        if is_superuser:
            return User.objects.create_superuser(
                username=username, email=email, password=password
            )
        return User.objects.create_user(
            username=username,
            email=email,
            password=password,
            is_staff=is_staff,
        )

    return _make_user
