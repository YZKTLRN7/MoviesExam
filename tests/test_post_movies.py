import pytest
from models.movie import Movie
import allure


@allure.epic("Работа с фильмами")
@allure.feature("Создание фильмов")
@allure.story("Успешное создание фильма")
@allure.description("""
Проверяем создание фильма через API:
- ID созданного фильма должен быть положительным;
- все поля созданного фильма должны соответствовать отправленным данным.
""")
@allure.severity(allure.severity_level.CRITICAL)
@allure.title("Успешное создание фильма")
@pytest.mark.smoke
@pytest.mark.movies
@pytest.mark.positive
def test_create_movie(created_movie, movie_data):
    with allure.step("Преобразуем ответ API в модель фильма"):
        movie = Movie(**created_movie)

    with allure.step("Проверяем ID созданного фильма"):
        assert movie.id > 0

    with allure.step("Сравниваем данные фильма с отправленными данными"):
        for key, value in movie_data.items():
            assert getattr(movie, key) == value


@allure.epic("Работа с фильмами")
@allure.feature("Создание фильмов")
@allure.story("Создание фильма без авторизации")
@allure.description("""
Проверяем, что неавторизованный пользователь
не может создать фильм. Ожидаем статус 401.
""")
@allure.severity(allure.severity_level.CRITICAL)
@allure.title("Попытка создания фильма без авторизации")
@pytest.mark.regression
@pytest.mark.movies
@pytest.mark.negative
def test_create_movie_unauthorized(api_manager, movie_data):
    with allure.step("Пытаемся создать фильм без авторизации"):
        response = api_manager.movies_api.create_movie(
            expected_status=401,
            **movie_data
        )


@allure.epic("Работа с фильмами")
@allure.feature("Создание фильмов")
@allure.story("Создание фильма без обязательного поля")
@allure.description("""
Проверяем, что API отклоняет создание фильма,
если в запросе отсутствует обязательное поле name.
Ожидаем статус 400.
""")
@allure.severity(allure.severity_level.NORMAL)
@allure.title("Создание фильма без названия")
@pytest.mark.regression
@pytest.mark.movies
@pytest.mark.negative
def test_create_movie_missing_name(super_admin, movie_data):
    with allure.step("Подготавливаем данные без обязательного поля name"):
        invalid_movie_data = movie_data.copy()
        invalid_movie_data.pop("name")

    with allure.step("Отправляем запрос на создание фильма"):
        super_admin.api.movies_api.create_movie(
            expected_status=400,
            **invalid_movie_data
        )


@allure.epic("Работа с фильмами")
@allure.feature("Создание фильмов")
@allure.story("Создание фильма с дублирующимся названием")
@allure.description("""
Проверяем, что API не позволяет создать фильм
с уже существующим названием. Ожидаем статус 409.
""")
@allure.severity(allure.severity_level.NORMAL)
@allure.title("Создание фильма с дублирующимся названием")
@pytest.mark.regression
@pytest.mark.movies
@pytest.mark.negative
def test_create_movie_duplicate_name(super_admin, created_movie, movie_data):
    with allure.step("Пытаемся создать фильм с дублирующимся названием"):
        response = super_admin.api.movies_api.create_movie(
            expected_status=409,
            **movie_data
        )


@allure.epic("Работа с фильмами")
@allure.feature("Создание фильмов")
@allure.story("Создание фильма пользователем без необходимых прав")
@allure.description("""
Проверяем, что обычный пользователь не может создавать фильмы.
Ожидаем статус 403.
""")
@allure.severity(allure.severity_level.CRITICAL)
@allure.title("Попытка создания фильма обычным пользователем")
@pytest.mark.regression
@pytest.mark.movies
@pytest.mark.negative
def test_create_movie_forbidden(common_user, movie_data):
    with allure.step("Пытаемся создать фильм от имени обычного пользователя"):
        common_user.api.movies_api.create_movie(
            expected_status=403,
            **movie_data
        )