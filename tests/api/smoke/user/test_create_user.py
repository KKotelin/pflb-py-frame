from collections.abc import Iterator
from decimal import Decimal

import allure
import pytest

from api.api_client import ApiClient
from api.client.user.user_client import UserClient
from api.model.user.create_user_response import CreateUserResponse
from api.response_validator import assert_status_code
from utils.data_generator import DataGenerator


@pytest.mark.api
@allure.feature("Пользователи")
@allure.story("Создание пользователя")
class TestCreateUser:
    @pytest.fixture(autouse=True)
    def delete_user(
        self,
        authorized_api_client: ApiClient,
    ) -> Iterator[None]:
        self.created_user_id: int | None = None

        yield

        if self.created_user_id is not None:
            user_client = UserClient(api_client=authorized_api_client)
            response = user_client.delete_user(self.created_user_id)
            assert_status_code(response, 204)

    def test_create_user(self, authorized_api_client):
        user_client = UserClient(api_client=authorized_api_client)
        user = DataGenerator.generate_user(Decimal("10000"))
        response = user_client.create_user(user)
        self.created_user_id = response.json().get("id")

        assert_status_code(response, 201)
        actual_user = CreateUserResponse.model_validate(response.json())

        assert actual_user.first_name == user.first_name
        assert actual_user.second_name == user.second_name
        assert actual_user.age == user.age
        assert actual_user.sex == user.sex
        assert actual_user.money == user.money
