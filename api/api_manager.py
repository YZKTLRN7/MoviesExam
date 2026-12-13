from api.auth_api import AuthApi
from api.movies_api import MoviesApi


class ApiManager:
    def __init__(self, session):
        self.auth_api = AuthApi(session)
        self.movies_api = MoviesApi(session)