import pytest
from data.test_data import MIN_PAGE_SIZE, MAX_PAGE_SIZE


@pytest.mark.positive
def test_get_movies(api_manager):
    response = api_manager.movies_api.get_movies()
    response_data = response.json()

    assert response.status_code == 200

    assert isinstance(response_data["movies"], list)
    assert response_data["movies"]
    assert len(response_data["movies"]) <= response_data["pageSize"]

    assert response_data["page"] == 1
    assert response_data["pageSize"] == 10

    assert response_data["count"] > 0
    assert response_data["pageCount"] > 0


@pytest.mark.flaky
@pytest.mark.positive
def test_get_movies_by_location(api_manager, published_movie):
    """
    Было сложно, но я словил на этом API нестабильный тест:
    - чтобы не хардкодить значение локации для теста, использовал в нём фикстуру для создания нового фильма;
    - проверка идёт по локации созданного фильма;
    - добавил в тест проверку на присутствие этого фильма в выдаче;
    - предположительно, из-за пагинации он оказывается в первой странице выдачи не всегда, поэтому тест падает.
    """
    location = published_movie["location"]

    response = api_manager.movies_api.get_movies(
        locations=[location],
        published=True,
        pageSize=20,
        createdAt="desc"
    )
    response_data = response.json()
    movies = response_data["movies"]

    assert response.status_code == 200
    assert movies

    assert all(
        movie["location"] == location
        for movie in movies
    )

    assert any(
        movie["id"] == published_movie["id"]
        for movie in movies
    )


@pytest.mark.positive
def test_get_movies_by_price(api_manager, published_movie):
    """
    Этот тест, на самом деле, тоже flaky по тем же самым причинам, однако шанс упасть у него значительно ниже.
    Если уберём последний ассерт из обоих тестов, то они станут нормальными, просто мне почему-то кажется, что он нужен.
    (но очевидно, что он не имеет целей именно в рамках тестирования API)
    А на самом деле, конечно, это всё заморочки, чтобы избежать хардкода тестовых параметров.
    Таким образом, реализация выходит компромиссная, и это, очевидно, плохо, и наверняка можно сделать лучше и изящнее.
    Нестабильность не является приемлемой платой за отказ от хардкода, это я понимаю и могу контролировать.
    """
    price = published_movie["price"]

    response = api_manager.movies_api.get_movies(
        minPrice=price - 1,
        maxPrice=price + 1,
        published=True,
        pageSize=20
    )
    response_data = response.json()
    movies = response_data["movies"]

    assert response.status_code == 200
    assert movies

    assert all(
        price - 1 <= movie["price"] <= price + 1
        for movie in movies
    )

    assert any(
        movie["id"] == published_movie["id"]
        for movie in movies
    )


@pytest.mark.parametrize( # вот этой штуке меня научил ИИ, честно признаюсь
    "page_size, expected_status",
    [
        (MIN_PAGE_SIZE - 1, 400),
        (MIN_PAGE_SIZE, 200),
        (MAX_PAGE_SIZE, 200),
        (MAX_PAGE_SIZE + 1, 400)
    ]
) #думал сделать просто негативный тест, потом до меня дошло, что можно сделать полноценный тест граничных значений
def test_get_movies_page_size_boundaries(api_manager, page_size, expected_status):
    response = api_manager.movies_api.get_movies(
        pageSize=page_size,
        expected_status=expected_status
    )

    assert response.status_code == expected_status