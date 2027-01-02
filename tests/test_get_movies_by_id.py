import pytest
from models.movie import Movie
import allure


@allure.epic("Работа с фильмами")
@allure.feature("Получение фильма по ID")
@allure.story("Получение существующего фильма")
@allure.description("""
Проверяем получение фильма по ID и соответствие данных ответа
данным, использованным при создании фильма.
""")
@allure.severity(allure.severity_level.CRITICAL)
@allure.title("Получение существующего фильма по ID")
@pytest.mark.smoke
@pytest.mark.movies
@pytest.mark.positive
def test_get_movie_by_id(api_manager, created_movie):
    with allure.step("Получаем ID созданного фильма"):
        movie_id = created_movie["id"]

    with allure.step("Отправляем запрос на получение фильма"):
        response = api_manager.movies_api.get_movie_by_id(movie_id)

    with allure.step("Проверяем структуру ответа"):
        movie = Movie(**response.json())

    with allure.step("Сравниваем данные фильма с исходными тестовыми данными"):
        assert movie.id == movie_id
        assert movie.name == created_movie["name"]
        assert movie.price == created_movie["price"]
        assert movie.description == created_movie["description"]
        assert movie.location == created_movie["location"]
        assert movie.published == created_movie["published"]
        assert movie.genreId == created_movie["genreId"]


@allure.epic("Работа с фильмами")
@allure.feature("Получение фильма по ID")
@allure.story("Получение несуществующего фильма")
@allure.description("""
Проверяем ответ API при запросе фильма с ID,
которого нет в базе данных. Ожидаем статус 404
и соответствующее сообщение об ошибке.
""")
@allure.severity(allure.severity_level.NORMAL)
@allure.title("Получение несуществующего фильма")
@pytest.mark.regression
@pytest.mark.movies
@pytest.mark.negative
def test_get_movie_by_id_negative(api_manager):
    with allure.step("Запрашиваем фильм с несуществующим ID"):
        response = api_manager.movies_api.get_movie_by_id(
            movie_id=999999999,
            expected_status=404
        )

    with allure.step("Проверяем данные ответа об ошибке"):
        response_data = response.json()

        assert response_data["message"] == "Фильм не найден"
        assert response_data["error"] == "Not Found"
        assert response_data["statusCode"] == 404


@allure.epic("Работа с фильмами")
@allure.feature("Получение фильма по ID")
@allure.story("Получение фильма с некорректным ID")
@allure.description("""
Проверяем поведение API при передаче некорректного ID фильма.
Этот сценарий не описан в сваггере и используется
для исследования обработки некорректных входных данных,
поэтому северити поставил майнор.
""")
@allure.severity(allure.severity_level.MINOR)
@allure.title("Получение фильма с некорректным ID")
@pytest.mark.regression
@pytest.mark.movies
@pytest.mark.negative
def test_get_movie_by_id_invalid_id(api_manager):
    with allure.step("Запрашиваем фильм с нечисловым ID"):
        response = api_manager.movies_api.get_movie_by_id(
            movie_id="abc",
            expected_status=500
        )

    with allure.step("Проверяем данные ответа об ошибке"):
        response_data = response.json()

        assert response_data["statusCode"] == 500
        assert response_data["message"] == "Internal server error"