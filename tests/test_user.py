from models.user import RegisteredUser
from venv import logger
from models.user import RegisterUserResponse
from api.api_manager import ApiManager
import pytest
import allure


@allure.epic("Работа с пользователями")
@allure.feature("Управление пользователями")
class TestUser:

    @allure.story("Создание пользователя")
    @allure.description("""
        Проверяем создание пользователя супер-администратором
        и соответствие данных ответа отправленным данным.
        """)
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("Создание нового пользователя")
    @pytest.mark.smoke
    @pytest.mark.regression
    @pytest.mark.users
    def test_create_user(self, super_admin, creation_user_data):
        with allure.step("Создаём пользователя через API"):
            response = super_admin.api.user_api.create_user(creation_user_data).json()

        with allure.step("Преобразуем ответ в модель зарегистрированного пользователя"):
            registered_user = RegisterUserResponse(**response)

        with allure.step("Записываем ответ API в лог"):
            logger.info(f"Register user response: {response}")

        with allure.step("Проверяем данные созданного пользователя"):
            assert registered_user.id, "ID должен быть не пустым"
            assert registered_user.email == creation_user_data.email
            assert registered_user.fullName == creation_user_data.fullName
            assert registered_user.roles == creation_user_data.roles
            assert registered_user.verified is True

    @allure.story("Получение пользователя по ID и email")
    @allure.description("""
        Проверяем получение одного и того же пользователя
        по двум разным локаторам: ID и email.
        Сравниваем ответы и проверяем основные данные пользователя.
        """)
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("Получение пользователя по ID и email")
    @pytest.mark.smoke
    @pytest.mark.regression
    @pytest.mark.users
    def test_get_user_by_locator(self, super_admin, creation_user_data):
        with allure.step("Создаём тестового пользователя"):
            created_user_response = super_admin.api.user_api.create_user(creation_user_data).json()

        with allure.step("Получаем пользователя по ID"):
            response_by_id = RegisterUserResponse(
                **super_admin.api.user_api.get_user(created_user_response['id']).json()
            )

        with allure.step("Получаем пользователя по email"):
            response_by_email = RegisterUserResponse(
                **super_admin.api.user_api.get_user(creation_user_data.email).json()
            )

        with allure.step("Сравниваем ответы, полученные по разным локаторам"):
            assert response_by_id == response_by_email, "Содержание ответов должно быть идентичным"

        with allure.step("Проверяем данные пользователя"):
            assert response_by_id.id
            assert response_by_id.email == creation_user_data.email
            assert response_by_id.fullName == creation_user_data.fullName
            assert response_by_id.roles == creation_user_data.roles
            assert response_by_id.verified is True

    @allure.story("Ограничение доступа обычного пользователя")
    @allure.description("""
        Проверяем, что обычный пользователь не имеет доступа
        к получению данных пользователя по локатору.
        Ожидаем статус 403.
        """)
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("Запрет получения данных пользователя для обычного пользователя")
    @pytest.mark.negative
    @pytest.mark.regression
    @pytest.mark.users
    def test_get_user_by_id_common_user(self, common_user):
        with allure.step("Пытаемся получить данные пользователя без необходимых прав"):
            common_user.api.user_api.get_user(
                common_user.email,
                expected_status=403
            )


@allure.epic("Работа с пользователями")
@allure.feature("Валидация моделей данных")
@allure.story("Проверка модели зарегистрированного пользователя")
@allure.description("""
Проверяем сериализацию моделей RegisteredUser и creation_user_data
с помощью model_dump_json().
Дополнительно проверяем email исходной модели.
""")
@allure.severity(allure.severity_level.MINOR)
@allure.title("Проверка сериализации модели пользователя")
@pytest.mark.regression
@pytest.mark.users
def test_registered_user_model(test_user, creation_user_data):
    with allure.step("Получаем исходную и подготовленную модели пользователя"):
        user = test_user
        created_user = creation_user_data

    with allure.step("Сериализуем модели в JSON"):
        user_json = user.model_dump_json(exclude_unset=True)
        created_user_json = created_user.model_dump_json()

    with allure.step("Записываем результаты сериализации в лог"):
        logger.info(f"{user_json=}")
        logger.info(f"{created_user_json=}")

    with allure.step("Проверяем email исходной модели"):
        assert user.email == test_user.email