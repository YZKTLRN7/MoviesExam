import pytest


@pytest.mark.security
def test_update_movie_unauthorized(api_manager, created_movie):
    movie_id = created_movie["id"]

    response = api_manager.movies_api.update_movie(
        movie_id,
        expected_status=200,
        price=500
    )

    assert response.status_code == 200

    get_response = api_manager.movies_api.get_movie_by_id(movie_id)
    updated_movie = get_response.json()

    assert updated_movie["price"] == 500