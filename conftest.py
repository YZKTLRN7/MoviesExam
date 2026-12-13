import pytest
import requests
from api.api_manager import ApiManager
from data.data_generator import get_movie_data

from api.auth_api import AuthApi
from config.super_admin_credentials import ADMIN_EMAIL, ADMIN_PASSWORD


@pytest.fixture #сессия без авторизации
def session():
    with requests.Session() as http_session:
        yield http_session


@pytest.fixture #сессия под суперадмином
def super_admin_session(session):
    if not ADMIN_EMAIL or not ADMIN_PASSWORD:
        pytest.fail("Нужна админская учётка!")

    auth_api = AuthApi(session)

    response = auth_api.login(
        email=ADMIN_EMAIL,
        password=ADMIN_PASSWORD
    )

    token = response.json().get("accessToken")

    if not token:
        pytest.fail("Не удалось получить токен!")

    auth_api.update_session_headers({
        "Authorization": f"Bearer {token}"
    })

    return session

@pytest.fixture #
def api_manager(session):
    return ApiManager(session)


@pytest.fixture
def super_admin_api_manager(super_admin_session):
    return ApiManager(super_admin_session)

@pytest.fixture
def created_movie(super_admin_api_manager):
    movie_data = get_movie_data()

    response = super_admin_api_manager.movies_api.create_movie(**movie_data)
    movie = response.json()

    yield movie

    super_admin_api_manager.movies_api.delete_movie(movie["id"])

@pytest.fixture # обнаружилось, что для некоторых тестов мне нужен гарантированно опубликованный фильм
def published_movie(super_admin_api_manager):
    movie_data = get_movie_data(published=True)
    response = super_admin_api_manager.movies_api.create_movie(**movie_data)
    movie = response.json()

    yield movie

    super_admin_api_manager.movies_api.delete_movie(movie["id"])