from collections.abc import Iterator

import pytest
import requests

from api.api_client import ApiClient
from api.client.auth.auth_client import AuthClient
from config.config_model import Settings
from config.setting import get_settings


@pytest.fixture
def settings() -> Settings:
    """Возвращает кешированные настройки выбранного стенда."""
    return get_settings()


@pytest.fixture
def api_session() -> Iterator[requests.Session]:
    """Создаёт HTTP-сессию и закрывает её после теста."""
    with requests.session() as session:
        yield session


@pytest.fixture
def api_client(api_session: requests.Session, settings: Settings) -> ApiClient:
    """Создаёт клиент без логина с настройками API стенда."""
    return ApiClient(session=api_session, settings=settings.api)


@pytest.fixture
def authorized_api_client(settings: Settings) -> Iterator[ApiClient]:
    """Выполняет логин в отдельной сессии и закрывает её после теста."""
    with requests.Session() as session:
        client = ApiClient(session=session, settings=settings.api)
        token = AuthClient(api_client=client).login(settings.auth)
        session.headers.update({"Authorization": f"Bearer {token}"})
        yield client
