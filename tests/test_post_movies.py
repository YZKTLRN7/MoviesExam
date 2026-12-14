import pytest


@pytest.mark.positive
def test_create_movie(created_movie, movie_data):
    assert isinstance(created_movie["id"], int)
    assert created_movie["id"] > 0


@pytest.mark.negative
def test_create_movie_unauthorized(api_manager, movie_data):
    response = api_manager.movies_api.create_movie(
        expected_status=401,
        **movie_data
    )

    assert response.status_code == 401


@pytest.mark.negative
def test_create_movie_missing_name(super_admin_api_manager, movie_data):
    invalid_movie_data = movie_data.copy()
    invalid_movie_data.pop("name")

    response = super_admin_api_manager.movies_api.create_movie(
        expected_status=400,
        **invalid_movie_data
    )
    response_data = response.json()

    assert response.status_code == 400


@pytest.mark.negative
def test_create_movie_duplicate_name(super_admin_api_manager, created_movie, movie_data):
    response = super_admin_api_manager.movies_api.create_movie(
        expected_status=409,
        **movie_data
    )

    assert response.status_code == 409