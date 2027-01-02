import pytest
import allure


@allure.epic("Работа с фильмами")
@allure.feature("Удаление фильмов")
@allure.story("Успешное удаление фильма")
@allure.description("""
Проверяем удаление существующего фильма:
1. Получаем ID созданного фильма.
2. Удаляем фильм через API.
3. Проверяем, что после удаления фильм больше не найден.
""")
@allure.severity(allure.severity_level.CRITICAL)
@allure.title("Удаление существующего фильма")
@pytest.mark.regression
@pytest.mark.movies
@pytest.mark.positive
def test_delete_movie(super_admin, created_movie):
    movie_id = created_movie["id"]

    super_admin.api.movies_api.delete_movie(movie_id)

    super_admin.api.movies_api.get_movie_by_id(
        movie_id,
        expected_status=404
    )


@allure.epic("Работа с фильмами")
@allure.feature("Удаление фильмов")
@allure.story("Удаление несуществующего фильма")
@allure.description("""
Проверяем, что API возвращает статус 404
при попытке удалить фильм, которого нет в базе данных.
""")
@allure.severity(allure.severity_level.NORMAL)
@allure.title("Попытка удаления несуществующего фильма")
@pytest.mark.regression
@pytest.mark.movies
@pytest.mark.negative
def test_delete_movie_not_found(super_admin):
    response = super_admin.api.movies_api.delete_movie(
        movie_id=999999999,
        expected_status=404
    )