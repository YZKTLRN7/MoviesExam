import pytest
import allure


@allure.epic("Работа с пользователями")
@allure.feature("Проверка данных пользователей в базе данных")
@allure.story("Поиск пользователя по ID и email")
@allure.description("""
Шаги:
1. Получаем пользователя из базы данных по ID и сравниваем с тестовым объектом.
2. Проверяем наличие пользователя в базе данных по email.
""")
@allure.severity(allure.severity_level.NORMAL)
@allure.title("Проверка поиска пользователя в базе данных")
@pytest.mark.regression
@pytest.mark.db
def test_db_requests(db_helper, created_test_user):
    with allure.step("Получаем пользователя из базы данных по ID"):
        assert created_test_user == db_helper.get_user_by_id(created_test_user.id)

    with allure.step("Проверяем наличие пользователя в базе данных по email"):
        assert db_helper.user_exists_by_email(created_test_user.email)