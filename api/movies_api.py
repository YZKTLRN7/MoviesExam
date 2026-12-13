from custom_requester.custom_requester import CustomRequester
from config.base_urls import MOVIES_BASE_URL

MOVIES = "/movies"
MOVIE_BY_ID = "/movies/{movie_id}"


class MoviesApi(CustomRequester):
    def __init__(self, session):
        super().__init__(session=session, base_url=MOVIES_BASE_URL)

    def get_movies(self, expected_status=200, **kwargs):
        response = self.send_request(
            method="GET",
            endpoint=MOVIES,
            params=kwargs,
            expected_status=(expected_status,)
        )
        return response

    def create_movie (self, **kwargs):
        response = self.send_request(
            method="POST",
            endpoint=MOVIES,
            data=kwargs,
            expected_status=(201,)
        )
        return response

    def delete_movie(self, movie_id):
        return self.send_request(
            method="DELETE",
            endpoint=MOVIE_BY_ID.format(movie_id=movie_id),
            expected_status=(200,)
        )

    def get_movie_by_id(self, movie_id, expected_status=200):
        return self.send_request(
            method="GET",
            endpoint=MOVIE_BY_ID.format(movie_id=movie_id),
            expected_status=(expected_status,)
        )