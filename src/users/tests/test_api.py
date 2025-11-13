import pytest


def _obtain_tokens(api_client, username: str, password: str):
    url = "/users/token/"
    response = api_client.post(
        url,
        {"username": username, "password": password},
        format="json",
    )
    return response


@pytest.mark.django_db
def test_obtain_token_success(api_client, create_user):
    response = _obtain_tokens(api_client, "alice", "pass1234")
    assert response.status_code == 200
    data = response.json()
    assert "access" in data and data["access"]
    assert "refresh" in data and data["refresh"]


@pytest.mark.django_db
def test_obtain_token_invalid_credentials(api_client):
    response = _obtain_tokens(api_client, "unknown", "badpass")
    assert response.status_code == 401


@pytest.mark.django_db
def test_refresh_token_success(api_client, create_user):
    create_user(username="bob", email="bob@example.com", password="pass1234")
    obtain = _obtain_tokens(api_client, "bob", "pass1234")
    refresh = obtain.json()["refresh"]

    url = "/users/token/refresh/"
    response = api_client.post(url, {"refresh": refresh}, format="json")
    assert response.status_code == 200
    assert "access" in response.json()


@pytest.mark.django_db
def test_users_list_requires_auth(api_client):
    response = api_client.get("/users/")
    assert response.status_code in (401, 403)


@pytest.mark.django_db
def test_users_list_returns_only_self_for_regular_user(api_client, create_user):
    u1 = create_user(username="u1", email="u1@example.com", password="pass1234")
    create_user(username="u2", email="u2@example.com", password="pass1234")

    # auth
    tokens = _obtain_tokens(api_client, "u1", "pass1234").json()
    api_client.credentials(HTTP_AUTHORIZATION=f"Bearer {tokens['access']}")

    response = api_client.get("/users/")
    assert response.status_code == 200
    data = response.json()

    # DRF camelCase renderer -> publicId, username, email
    assert isinstance(data, list)
    assert len(data) == 1
    assert data[0]["username"] == "u1"
    assert data[0]["email"] == "u1@example.com"
    assert data[0]["publicId"]  # exists


@pytest.mark.django_db
def test_users_list_returns_all_for_superuser(api_client, create_user):
    create_user(username="u1", email="u1@example.com", password="pass1234")
    create_user(
        username="admin",
        email="admin@example.com",
        password="pass1234",
        is_superuser=True,
    )

    tokens = _obtain_tokens(api_client, "admin", "pass1234").json()
    api_client.credentials(HTTP_AUTHORIZATION=f"Bearer {tokens['access']}")

    response = api_client.get("/users/")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) >= 2


@pytest.mark.django_db
def test_user_detail_self_ok_and_other_404(api_client, create_user):
    me = create_user(username="me", email="me@example.com", password="pass1234")
    other = create_user(
        username="other", email="other@example.com", password="pass1234"
    )

    tokens = _obtain_tokens(api_client, "me", "pass1234").json()
    api_client.credentials(HTTP_AUTHORIZATION=f"Bearer {tokens['access']}")

    # self by public id
    url_self = f"/users/{me.public_id}/"
    r1 = api_client.get(url_self)
    assert r1.status_code == 200
    assert r1.json()["username"] == "me"

    # other should be filtered out -> 404
    url_other = f"/users/{other.public_id}/"
    r2 = api_client.get(url_other)
    assert r2.status_code == 404
