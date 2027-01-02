import pytest
import allure

from data.data_generator import get_movie_data


@allure.epic("Работа с фильмами")
@allure.feature("Управление фильмами")
@allure.story("Создание и удаление фильма")
@allure.description("""
Проверяем создание и удаление фильма через API
с контролем изменений непосредственно в базе данных.

Шаги:
1. Проверяем отсутствие фильма в базе данных.
2. Создаём фильм через API.
3. Проверяем появление фильма в базе данных.
4. Удаляем фильм через API.
5. Проверяем отсутствие фильма в базе данных.
""")
@allure.severity(allure.severity_level.CRITICAL)
@allure.title("Создание и удаление фильма с проверкой базы данных")
@pytest.mark.regression
@pytest.mark.db
def test_create_and_delete_movie(super_admin, db_helper):
    with allure.step("Генерируем тестовые данные фильма"):
        movie_data = get_movie_data()

    with allure.step("Проверяем, что фильма ещё нет в базе данных"):
        assert db_helper.get_movie_by_name(movie_data["name"]) is None

    with allure.step("Создаём фильм через API"):
        super_admin.api.movies_api.create_movie(**movie_data)

    with allure.step("Проверяем, что фильм появился в базе данных"):
        created_movie = db_helper.get_movie_by_name(movie_data["name"])
        assert created_movie is not None

    with allure.step("Удаляем фильм через API"):
        super_admin.api.movies_api.delete_movie(created_movie.id)

    with allure.step("Проверяем, что фильм удалён из базы данных"):
        assert db_helper.get_movie_by_name(movie_data["name"]) is None