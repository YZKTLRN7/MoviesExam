from custom_requester.custom_requester import CustomRequester
from config.base_urls import AUTH_BASE_URL
from models.user import RegisteredUser

LOGIN = "/login"
REGISTER = "/register"


class AuthApi(CustomRequester):
    def __init__(self, session):
        super().__init__(session=session, base_url=AUTH_BASE_URL)

    def login(self, email, password, expected_status=201):
        return self.send_request(
            method="POST",
            endpoint=LOGIN,
            data={
                "email": email,
                "password": password
            },
            expected_status=(expected_status,)
        )

    def register_user(self, user_data: RegisteredUser):
        return self.send_request(
            method="POST",
            endpoint=REGISTER,
            data=user_data
        )


    def authenticate(self, user_creds):
        response = self.login(*user_creds).json()

        if "accessToken" not in response:
            raise KeyError("token is missing")

        token = response["accessToken"]
        self.update_session_headers({"Authorization": f"Bearer {token}"})