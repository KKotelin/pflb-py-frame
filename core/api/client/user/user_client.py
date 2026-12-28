from typing import Any

import allure
from requests import Response

from api.api_client import ApiClient
from api.endpoint.user_endpoint import UserEndpoint
from api.model.user.create_user_request import CreateUserRequest

#todo Пока что метод создания пользователя возвращает response. Подумать о дессериализации в модельку. Пока что оставить так
class UserClient:
    def __init__(self, api_client: ApiClient) -> None:
        self.api_client = api_client

    def create_user(
        self,
        user: CreateUserRequest | dict[str, Any],
    ) -> Response:
        with allure.step("Создать пользователя через API"):
            payload = (
                user.model_dump(mode="json", by_alias=True)
                if isinstance(user, CreateUserRequest)
                else user
            )
            return self.api_client.post(
                path=UserEndpoint.CREATE_USER,
                json=payload,
            )

    def delete_user(self, user_id: int) -> Response:
        with allure.step("Удалить пользователя через API"):
            return self.api_client.delete(
                path=UserEndpoint.DELETE_USER.format(userId=user_id),
            )
