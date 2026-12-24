import pytest


@pytest.mark.positive
def test_create_movie(created_movie, movie_data):
    assert isinstance(created_movie["id"], int)
    assert created_movie["id"] > 0

    for key, value in movie_data.items():
        assert created_movie[key] == value


@pytest.mark.negative
def test_create_movie_unauthorized(api_manager, movie_data):
    response = api_manager.movies_api.create_movie(
        expected_status=401,
        **movie_data
    )


@pytest.mark.negative
def test_create_movie_missing_name(super_admin, movie_data):
    invalid_movie_data = movie_data.copy()
    invalid_movie_data.pop("name")

    super_admin.api.movies_api.create_movie(
        expected_status=400,
        **invalid_movie_data
    )


@pytest.mark.negative
def test_create_movie_duplicate_name(super_admin, created_movie, movie_data):
    response = super_admin.api.movies_api.create_movie(
        expected_status=409,
        **movie_data
    )


@pytest.mark.negative
def test_create_movie_forbidden(common_user, movie_data):
    common_user.api.movies_api.create_movie(
        expected_status=403,
        **movie_data
    )