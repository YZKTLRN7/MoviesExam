import pytest
from models.movie import Movie
import allure


@allure.epic("Работа с фильмами")
@allure.feature("Обновление фильмов")
@allure.story("Успешное обновление фильма")
@allure.description("""
Проверяем обновление цены существующего фильма через API.
После обновления получаем фильм повторным GET-запросом
и проверяем, что цена изменилась.
""")
@allure.severity(allure.severity_level.CRITICAL)
@allure.title("Успешное обновление цены фильма")
@pytest.mark.regression
@pytest.mark.movies
@pytest.mark.positive
def test_update_movie(super_admin, created_movie):
    with allure.step("Получаем ID фильма и рассчитываем новую цену"):
        movie_id = created_movie["id"]
        new_price = created_movie["price"] + 100

    with allure.step("Обновляем цену фильма через API"):
        super_admin.api.movies_api.update_movie(
            movie_id,
            price=new_price
        )

    with allure.step("Получаем обновлённый фильм"):
        get_response = super_admin.api.movies_api.get_movie_by_id(movie_id)
        updated_movie = Movie(**get_response.json())

    with allure.step("Проверяем, что цена фильма изменилась"):
        assert updated_movie.price == new_price


@allure.epic("Работа с фильмами")
@allure.feature("Обновление фильмов")
@allure.story("Обновление фильма с некорректными данными")
@allure.description("""
Проверяем, что API отклоняет обновление фильма,
если вместо числового значения цены передана строка.
Ожидаем статус 400.
""")
@allure.severity(allure.severity_level.NORMAL)
@allure.title("Обновление фильма с некорректными данными")
@pytest.mark.regression
@pytest.mark.movies
@pytest.mark.negative
def test_update_movie_invalid_data(super_admin, created_movie):
    with allure.step("Получаем ID созданного фильма"):
        movie_id = created_movie["id"]

    with allure.step("Отправляем запрос с некорректным значением цены"):
        response = super_admin.api.movies_api.update_movie(
            movie_id,
            expected_status=400,
            price="invalid"
        )


@allure.epic("Работа с фильмами")
@allure.feature("Обновление фильмов")
@allure.story("Обновление несуществующего фильма")
@allure.description("""
Проверяем, что API возвращает статус 404
при попытке обновить фильм, которого не существует.
""")
@allure.severity(allure.severity_level.NORMAL)
@allure.title("Обновление несуществующего фильма")
@pytest.mark.regression
@pytest.mark.movies
@pytest.mark.negative
def test_update_movie_not_found(super_admin):
    with allure.step("Пытаемся обновить несуществующий фильм"):
        response = super_admin.api.movies_api.update_movie(
            movie_id=999999999,
            expected_status=404,
            price=500
        )


@allure.epic("Работа с фильмами")
@allure.feature("Обновление фильмов")
@allure.story("Обновление фильма без авторизации")
@allure.description("""
Проверяем, что неавторизованный пользователь
не может обновить фильм. Ожидаем статус 401.
""")
@allure.severity(allure.severity_level.CRITICAL)
@allure.title("Попытка обновления фильма без авторизации")
@pytest.mark.regression
@pytest.mark.movies
@pytest.mark.negative
def test_update_movie_unauthorized(api_manager, created_movie):
    with allure.step("Получаем ID созданного фильма"):
        movie_id = created_movie["id"]

    with allure.step("Пытаемся обновить фильм без авторизации"):
        response = api_manager.movies_api.update_movie(
            movie_id,
            expected_status=401,
            price=500
        )