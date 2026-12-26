from models.user import RegisteredUser
from venv import logger
from models.user import RegisterUserResponse
from api.api_manager import ApiManager


class TestUser:

    def test_create_user(self, super_admin, creation_user_data):
        response = super_admin.api.user_api.create_user(creation_user_data).json()

        registered_user = RegisterUserResponse(**response)

        logger.info(f"Register user response: {response}")

        assert registered_user.id, "ID должен быть не пустым"
        assert registered_user.email == creation_user_data.email
        assert registered_user.fullName == creation_user_data.fullName
        assert registered_user.roles == creation_user_data.roles
        assert registered_user.verified is True


    def test_get_user_by_locator(self, super_admin, creation_user_data):
        created_user_response = super_admin.api.user_api.create_user(creation_user_data).json()

        response_by_id = RegisterUserResponse(
            **super_admin.api.user_api.get_user(created_user_response['id']).json()
        )
        response_by_email = RegisterUserResponse(
            **super_admin.api.user_api.get_user(creation_user_data.email).json()
        )

        assert response_by_id == response_by_email, "Содержание ответов должно быть идентичным"
        assert response_by_id.id
        assert response_by_id.email == creation_user_data.email
        assert response_by_id.fullName == creation_user_data.fullName
        assert response_by_id.roles == creation_user_data.roles
        assert response_by_id.verified is True

    def test_get_user_by_id_common_user(self, common_user):
        common_user.api.user_api.get_user(common_user.email, expected_status=403)


def test_registered_user_model(test_user, creation_user_data):
    user = test_user
    created_user = creation_user_data

    user_json = user.model_dump_json(exclude_unset=True)
    created_user_json = created_user.model_dump_json()

    logger.info(f"{user_json=}")
    logger.info(f"{created_user_json=}")

    assert user.email == test_user.email