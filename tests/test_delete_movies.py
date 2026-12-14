import pytest


@pytest.mark.positive
def test_delete_movie(super_admin_api_manager, created_movie):
    movie_id = created_movie["id"]

    response = super_admin_api_manager.movies_api.delete_movie(movie_id)

    assert response.status_code == 200


@pytest.mark.negative
def test_delete_movie_not_found(super_admin_api_manager):
    response = super_admin_api_manager.movies_api.delete_movie(
        movie_id=999999999,
        expected_status=404
    )

    assert response.status_code == 404