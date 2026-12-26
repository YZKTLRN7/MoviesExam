from api.api_manager import ApiManager
from models.user import RegisterUserResponse, RegisteredUser, LoginResponse

def test_super_admin_authentication(super_admin):
    assert super_admin.api.session.headers.get("Authorization")


def test_register_user(api_manager: ApiManager, test_user: RegisteredUser):
    response = api_manager.auth_api.register_user(user_data=test_user)

    register_user_response = RegisterUserResponse(**response.json())

    assert register_user_response.email == test_user.email
    assert register_user_response.fullName == test_user.fullName

def test_login_user(super_admin):
    response = super_admin.api.auth_api.login(*super_admin.creds)

    login_response = LoginResponse(**response.json())

    assert login_response.user.email == super_admin.email
    assert login_response.accessToken