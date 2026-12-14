import pytest


@pytest.mark.positive
def test_update_movie(super_admin_api_manager, created_movie):
    movie_id = created_movie["id"]
    new_price = created_movie["price"] + 100

    response = super_admin_api_manager.movies_api.update_movie(
        movie_id,
        price=new_price
    )

    assert response.status_code == 200

    get_response = super_admin_api_manager.movies_api.get_movie_by_id(movie_id)
    updated_movie = get_response.json()

    assert get_response.status_code == 200
    assert updated_movie["price"] == new_price


@pytest.mark.negative
def test_update_movie_invalid_data(super_admin_api_manager, created_movie):
    movie_id = created_movie["id"]

    response = super_admin_api_manager.movies_api.update_movie(
        movie_id,
        expected_status=400,
        price="invalid"
    )

    assert response.status_code == 400


@pytest.mark.negative
def test_update_movie_not_found(super_admin_api_manager):
    response = super_admin_api_manager.movies_api.update_movie(
        movie_id=999999999,
        expected_status=404,
        price=500
    )

    assert response.status_code == 404


@pytest.mark.negative
@pytest.mark.xfail(
    reason="PATCH allows unauthenticated movie updates, see test_security_issue.py",
    strict=True
)
def test_update_movie_unauthorized(api_manager, created_movie):
    movie_id = created_movie["id"]

    response = api_manager.movies_api.update_movie(
        movie_id,
        expected_status=401,
        price=500
    )

    assert response.status_code == 401
