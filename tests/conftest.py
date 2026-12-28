from collections.abc import Iterator
from typing import Any

import psycopg
import pytest
import requests
from psycopg import Connection
from psycopg.rows import dict_row

from api.api_client import ApiClient
from api.client.auth.auth_client import AuthClient
from config.config_model import DbSettings, Settings
from config.setting import get_db_settings, get_settings


@pytest.fixture
def settings() -> Settings:
    """Возвращает кешированные настройки выбранного стенда."""
    return get_settings()


@pytest.fixture
def db_settings() -> DbSettings:
    """Проверяет настройки БД только для тестов, запросивших эту фикстуру."""
    return get_db_settings()


@pytest.fixture
def db_connection(db_settings: DbSettings) -> Iterator[Connection[dict[str, Any]]]:
    """Создаёт read-only соединение на один тест и гарантирует его закрытие."""
    with psycopg.connect(
        host=db_settings.host,
        port=db_settings.port,
        dbname=db_settings.dbname,
        user=db_settings.user,
        password=db_settings.password.get_secret_value(),
        connect_timeout=db_settings.connect_timeout,
        autocommit=True,
        row_factory=dict_row,
        options=(
            "-c default_transaction_read_only=on "
            f"-c statement_timeout={db_settings.statement_timeout * 1000}"
        ),
    ) as connection:
        yield connection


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
