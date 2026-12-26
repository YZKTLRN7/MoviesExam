import pytest
from models.movie import Movie


@pytest.mark.positive
def test_get_movie_by_id(api_manager, created_movie):
    movie_id = created_movie["id"]

    response = api_manager.movies_api.get_movie_by_id(movie_id)
    movie = Movie(**response.json())

    assert movie.id == movie_id
    assert movie.name == created_movie["name"]
    assert movie.price == created_movie["price"]
    assert movie.description == created_movie["description"]
    assert movie.location == created_movie["location"]
    assert movie.published == created_movie["published"]
    assert movie.genreId == created_movie["genreId"]


@pytest.mark.negative
def test_get_movie_by_id_negative(api_manager):
    response = api_manager.movies_api.get_movie_by_id(
        movie_id=999999999,
        expected_status=404
    )
    response_data = response.json()

    assert response_data["message"] == "Фильм не найден"
    assert response_data["error"] == "Not Found"
    assert response_data["statusCode"] == 404


@pytest.mark.negative
def test_get_movie_by_id_invalid_id(api_manager):
    response = api_manager.movies_api.get_movie_by_id(
        movie_id="abc",
        expected_status=500
    )
    response_data = response.json()

    assert response_data["statusCode"] == 500
    assert response_data["message"] == "Internal server error"
# в сваггере такой вариант и код прописаны не были, но решил посмотреть, что будет, если отправить некорректный айди