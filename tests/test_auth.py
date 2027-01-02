from api.api_manager import ApiManager
from models.user import RegisterUserResponse, RegisteredUser, LoginResponse
import pytest
import allure

@allure.epic("Пользователи")
@allure.feature("Аутентификация и регистрация")
@allure.story("Авторизация суперадмина")
@allure.description("""
Проверяем, что после авторизации под суперадмином
в заголовках API-сессии присутствует Authorization.
""")
@allure.severity(allure.severity_level.CRITICAL)
@allure.title("Проверка авторизации суперадмина")
@pytest.mark.smoke
@pytest.mark.auth
@pytest.mark.positive
def test_super_admin_authentication(super_admin):
    assert super_admin.api.session.headers.get("Authorization")


@allure.epic("Пользователи")
@allure.feature("Аутентификация и регистрация")
@allure.story("Регистрация нового пользователя")
@allure.description("""
Проверяем регистрацию нового пользователя через API
и соответствие данных ответа отправленным данным.
""")
@allure.severity(allure.severity_level.NORMAL)
@allure.title("Регистрация нового пользователя")
@pytest.mark.regression
@pytest.mark.auth
@pytest.mark.positive
def test_register_user(api_manager: ApiManager, test_user: RegisteredUser):
    response = api_manager.auth_api.register_user(user_data=test_user)

    register_user_response = RegisterUserResponse(**response.json())

    assert register_user_response.email == test_user.email
    assert register_user_response.fullName == test_user.fullName


@allure.epic("Пользователи")
@allure.feature("Аутентификация и регистрация")
@allure.story("Вход пользователя")
@allure.description("""
Проверяем вход суперадмина через API,
корректность данных пользователя и получение access token.
""")
@allure.severity(allure.severity_level.CRITICAL)
@allure.title("Вход суперадмина в систему")
@pytest.mark.smoke
@pytest.mark.auth
@pytest.mark.positive
def test_login_user(super_admin):
    response = super_admin.api.auth_api.login(*super_admin.creds)

    login_response = LoginResponse(**response.json())

    assert login_response.user.email == super_admin.email
    assert login_response.accessToken