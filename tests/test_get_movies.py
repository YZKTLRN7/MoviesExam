import pytest
from data.test_data import MIN_PAGE_SIZE, MAX_PAGE_SIZE
from models.movie import MoviesResponse
import allure


@allure.epic("Работа с фильмами")
@allure.feature("Получение списка фильмов")
@allure.story("Получение списка фильмов без фильтров")
@allure.description("""
Проверяем получение списка фильмов без дополнительных параметров:
- список фильмов не пустой;
- количество фильмов не превышает размер страницы;
- возвращаются корректные номер и размер страницы;
- общее количество фильмов и количество страниц больше нуля.
""")
@allure.severity(allure.severity_level.CRITICAL)
@allure.title("Получение списка фильмов")
@pytest.mark.smoke
@pytest.mark.movies
@pytest.mark.positive
def test_get_movies(api_manager):
    with allure.step("Отправляем запрос на получение списка фильмов"):
        response = api_manager.movies_api.get_movies()

    with allure.step("Проверяем структуру ответа"):
        movies_response = MoviesResponse(**response.json())

    with allure.step("Проверяем содержимое списка фильмов"):
        assert movies_response.movies
        assert len(movies_response.movies) <= movies_response.pageSize

    with allure.step("Проверяем параметры пагинации"):
        assert movies_response.page == 1
        assert movies_response.pageSize == 10

    with allure.step("Проверяем общее количество фильмов и страниц"):
        assert movies_response.count > 0
        assert movies_response.pageCount > 0


@allure.epic("Работа с фильмами")
@allure.feature("Фильтрация списка фильмов")
@allure.story("Фильтрация по локации")
@allure.description("""
Проверяем фильтрацию опубликованных фильмов по локации.
Локацию берём из созданного фильма, чтобы не задавать её вручную.
Дополнительно проверяем, что созданный фильм присутствует в выдаче.
Тест может быть нестабильным из-за пагинации.
""")
@allure.severity(allure.severity_level.NORMAL)
@allure.title("Фильтрация фильмов по локации")
@pytest.mark.regression
@pytest.mark.movies
@pytest.mark.flaky
@pytest.mark.positive
def test_get_movies_by_location(api_manager, published_movie):
    with allure.step("Получаем локацию созданного фильма"):
        location = published_movie["location"]

    with allure.step("Запрашиваем опубликованные фильмы с нужной локацией"):
        response = api_manager.movies_api.get_movies(
            locations=[location],
            published=True,
            pageSize=20,
            createdAt="desc"
        )

    with allure.step("Проверяем структуру и содержимое ответа"):
        movies_response = MoviesResponse(**response.json())
        movies = movies_response.movies

        assert movies

    with allure.step("Проверяем локацию всех полученных фильмов"):
        assert all(
            movie.location == location
            for movie in movies
        )

    with allure.step("Проверяем наличие созданного фильма в выдаче"):
        assert any(
            movie.id == published_movie["id"]
            for movie in movies
        )


@allure.epic("Работа с фильмами")
@allure.feature("Фильтрация списка фильмов")
@allure.story("Фильтрация по цене")
@allure.description("""
Проверяем фильтрацию опубликованных фильмов по диапазону цен.
Границы диапазона формируются на основе цены созданного фильма.
Дополнительно проверяем присутствие этого фильма в выдаче.
Этот тест тоже может быть нестабильным.
""")
@allure.severity(allure.severity_level.NORMAL)
@allure.title("Фильтрация фильмов по цене")
@pytest.mark.flaky
@pytest.mark.regression
@pytest.mark.movies
@pytest.mark.positive
def test_get_movies_by_price(api_manager, published_movie):
    with allure.step("Получаем цену созданного фильма"):
        price = published_movie["price"]

    with allure.step("Запрашиваем опубликованные фильмы в заданном диапазоне цен"):
        response = api_manager.movies_api.get_movies(
            minPrice=price - 1,
            maxPrice=price + 1,
            published=True,
            pageSize=20
        )

    with allure.step("Проверяем структуру и содержимое ответа"):
        movies_response = MoviesResponse(**response.json())
        movies = movies_response.movies

        assert movies

    with allure.step("Проверяем цены полученных фильмов"):
        assert all(
            price - 1 <= movie.price <= price + 1
            for movie in movies
        )

    with allure.step("Проверяем наличие созданного фильма в выдаче"):
        assert any(
            movie.id == published_movie["id"]
            for movie in movies
        )


@allure.epic("Работа с фильмами")
@allure.feature("Пагинация списка фильмов")
@allure.story("Проверка граничных значений pageSize")
@allure.description("""
Проверяем граничные значения размера страницы:
- значение ниже минимального должно приводить к ошибке 400;
- минимальное и максимальное допустимые значения должны приниматься;
- значение выше максимального должно приводить к ошибке 400.
""")
@allure.severity(allure.severity_level.NORMAL)
@allure.title("Проверка граничных значений pageSize")
@pytest.mark.regression
@pytest.mark.movies
@pytest.mark.parametrize(
    "page_size, expected_status",
    [
        (MIN_PAGE_SIZE - 1, 400),
        (MIN_PAGE_SIZE, 200),
        (MAX_PAGE_SIZE, 200),
        (MAX_PAGE_SIZE + 1, 400)
    ]
)
def test_get_movies_page_size_boundaries(api_manager, page_size, expected_status):
    with allure.step(f"Запрашиваем список фильмов с pageSize={page_size}"):
        response = api_manager.movies_api.get_movies(
            pageSize=page_size,
            expected_status=expected_status
        )

    if expected_status == 200:
        with allure.step("Проверяем структуру успешного ответа"):
            movies_response = MoviesResponse(**response.json())


@allure.epic("Работа с фильмами")
@allure.feature("Фильтрация списка фильмов")
@allure.story("Фильтрация по различным параметрам")
@allure.description("""
Проверяем фильтрацию списка фильмов по различным параметрам:
- диапазону цен;
- локации;
- жанру.

Для каждого набора параметров проверяем, что все фильмы в ответе
соответствуют заданному фильтру.
""")
@allure.severity(allure.severity_level.NORMAL)
@allure.title("Фильтрация фильмов по различным параметрам")
@pytest.mark.positive
@pytest.mark.regression
@pytest.mark.movies
@pytest.mark.parametrize(
    "filter_params, field, expected_value",
    [
        ({"minPrice": 1, "maxPrice": 1000}, "price", (1, 1000)),
        ({"locations": ["MSK"]}, "location", "MSK"),
        ({"genreId": 1}, "genreId", 1)
    ],
    ids=[
        "filter_by_price",
        "filter_by_location",
        "filter_by_genre"
    ]
)
def test_get_movies_by_filters(api_manager, filter_params, field, expected_value):
    with allure.step(f"Запрашиваем фильмы с параметрами фильтрации: {filter_params}"):
        response = api_manager.movies_api.get_movies(**filter_params)

    with allure.step("Проверяем структуру и содержимое ответа"):
        movies_response = MoviesResponse(**response.json())
        movies = movies_response.movies

        assert movies

    with allure.step(f"Проверяем соответствие фильтру по полю {field}"):
        if isinstance(expected_value, tuple):
            min_price, max_price = expected_value
            assert all(
                min_price <= getattr(movie, field) <= max_price
                for movie in movies
            )
        else:
            assert all(
                getattr(movie, field) == expected_value
                for movie in movies
            )