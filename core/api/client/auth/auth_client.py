import allure

from api.api_client import ApiClient
from api.endpoint.auth_endpoint import AuthEndpoint
from api.model.auth.auth_request import AuthRequest
from api.model.auth.auth_response import AuthResponse
from api.response_validator import assert_status_code
from config.config_model import UserCredentials


class AuthClient:
    def __init__(self, api_client: ApiClient) -> None:
        self.api_client = api_client

    def login(self, credentials: UserCredentials) -> str:
        with allure.step(
            "Авторизоваться в сервисе под пользователем: "
            + credentials.username
        ):
            payload = AuthRequest(
                username=credentials.username,
                password=credentials.password.get_secret_value(),
            )
            response = self.api_client.post(
                path=AuthEndpoint.LOGIN,
                json=payload.model_dump(),
            )
            assert_status_code(response, 202)
            login_response = AuthResponse.model_validate(response.json())

            return login_response.access_token
