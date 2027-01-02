import pytest
import requests
from api.api_manager import ApiManager
from data.data_generator import get_movie_data
from entities.user import User
from resources.user_creds import SuperAdminCreds
from data.data_generator import DataGenerator
from constants.roles import Roles
from models.user import RegisteredUser
from sqlalchemy.orm import Session
from db_requester.db_client import get_db_session
from typing import Generator
from db_requester.db_helpers import DBHelper

from api.auth_api import AuthApi
from config.super_admin_credentials import ADMIN_EMAIL, ADMIN_PASSWORD


@pytest.fixture
def super_admin(user_session):
    new_session = user_session()

    super_admin = User(
        SuperAdminCreds.USERNAME,
        SuperAdminCreds.PASSWORD,
        [Roles.SUPER_ADMIN.value],
        new_session)

    super_admin.api.auth_api.authenticate(super_admin.creds)
    return super_admin


@pytest.fixture #сессия без авторизации
def session():
    with requests.Session() as http_session:
        yield http_session


@pytest.fixture
def user_session():
    user_pool = []

    def _create_user_session():
        session = requests.Session()
        user_session = ApiManager(session)
        user_pool.append(user_session)
        return user_session

    yield _create_user_session

    for user in user_pool:
        user.close_session()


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


@pytest.fixture
def api_manager(session):
    return ApiManager(session)


@pytest.fixture
def super_admin_api_manager(super_admin_session):
    return ApiManager(super_admin_session)


@pytest.fixture
def movie_data():
    return get_movie_data()


@pytest.fixture
def created_movie(super_admin, movie_data):
    response = super_admin.api.movies_api.create_movie(**movie_data)
    movie = response.json()

    yield movie

    response = super_admin.api.movies_api.get_movie_by_id(
        movie["id"],
        expected_status=(200, 404)
    )

    if response.status_code == 200:
        super_admin.api.movies_api.delete_movie(movie["id"])


@pytest.fixture
def published_movie_data():
    return get_movie_data(published=True)


@pytest.fixture # обнаружилось, что для некоторых тестов мне нужен гарантированно опубликованный фильм
def published_movie(super_admin, published_movie_data):
    response = super_admin.api.movies_api.create_movie(**published_movie_data)
    movie = response.json()

    yield movie

    super_admin.api.movies_api.delete_movie(movie["id"])


@pytest.fixture(scope="function")
def test_user() -> RegisteredUser:
    password = DataGenerator.generate_random_password()

    return RegisteredUser(
        email=DataGenerator.generate_random_email(),
        fullName=DataGenerator.generate_random_full_name(),
        password=password,
        passwordRepeat=password,
    )


@pytest.fixture(scope="function")
def creation_user_data(test_user):
    return test_user.model_copy(update={
        "verified": True,
        "banned": False
    })


@pytest.fixture
def common_user(user_session, super_admin, creation_user_data):
    new_session = user_session()

    common_user = User(
        creation_user_data.email,
        creation_user_data.password,
        [Roles.USER.value],
        new_session
    )

    super_admin.api.user_api.create_user(creation_user_data)

    common_user.api.auth_api.authenticate(common_user.creds)
    return common_user


@pytest.fixture
def admin(user_session, super_admin, creation_user_data):
    new_session = user_session()

    admin = User(
        creation_user_data.email,
        creation_user_data.password,
        [Roles.ADMIN.value],
        new_session)

    super_admin.api.user_api.create_user(creation_user_data)
    admin.api.auth_api.authenticate(admin.creds)
    return admin


@pytest.fixture(scope="module")
def db_session() -> Generator[Session, None, None]:
    db_session = get_db_session()
    yield db_session
    db_session.close()


@pytest.fixture(scope="function")
def db_helper(db_session) -> DBHelper:
    db_helper = DBHelper(db_session)
    return db_helper

@pytest.fixture(scope="function")
def created_test_user(db_helper):
    user = db_helper.create_test_user(DataGenerator.generate_user_data())
    yield user
    if db_helper.get_user_by_id(user.id):
        db_helper.delete_user(user)