import pytest


@pytest.mark.positive
def test_get_movie_by_id(api_manager, created_movie):
    movie_id = created_movie["id"]

    response = api_manager.movies_api.get_movie_by_id(movie_id)
    response_data = response.json()

    assert response.status_code == 200
    assert response_data["id"] == movie_id
    assert response_data["name"] == created_movie["name"]
    assert response_data["price"] == created_movie["price"]
    assert response_data["description"] == created_movie["description"]
    assert response_data["location"] == created_movie["location"]
    assert response_data["published"] == created_movie["published"]
    assert response_data["genreId"] == created_movie["genreId"]


@pytest.mark.negative
def test_get_movie_by_id_negative(api_manager):
    response = api_manager.movies_api.get_movie_by_id(
        movie_id=999999999,
        expected_status=404
    )
    response_data = response.json()

    assert response.status_code == 404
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

    assert response.status_code == 500
    assert response_data["statusCode"] == 500
    assert response_data["message"] == "Internal server error"
# в сваггере такой вариант и код прописаны не были, но решил посмотреть, что будет, если отправить некорректный айди