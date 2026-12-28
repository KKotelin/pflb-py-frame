from functools import lru_cache
from os import getenv
from pathlib import Path

from dotenv import load_dotenv

from config.config_model import ApiSettings, DbSettings, Settings, UserCredentials
from config.environment import Environment


ENV_FILE = Path(__file__).resolve().parents[2] / ".env"


def _get_required_env(name: str) -> str:
    """Читает обязательную переменную или сообщает об её отсутствии."""
    value = getenv(name)
    if value is None or value == "":
        raise ValueError(f"Environment variable {name} is required")
    return value


def _get_environment() -> Environment:
    """Загружает .env и определяет выбранный стенд."""
    load_dotenv(ENV_FILE, override=False)

    try:
        return Environment(_get_required_env("ENV"))
    except ValueError:
        raise ValueError("ENV not found") from None


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """Загружает, проверяет и кеширует настройки выбранного стенда.

    Переменные процесса имеют приоритет над .env.
    ENV определяет выбор DEV_* или PROD_*.
    Для переключения стенда нужен новый запуск.
    """
    env = _get_environment()
    prefix = env.value.upper()
    return Settings(
        env=env,
        api=ApiSettings(
            base_url=_get_required_env(f"{prefix}_API_URL"),
            timeout=getenv(f"{prefix}_API_TIMEOUT") or 10,
        ),
        auth=UserCredentials(
            username=_get_required_env(f"{prefix}_USERNAME"),
            password=_get_required_env(f"{prefix}_PASSWORD"),
        ),
    )


@lru_cache(maxsize=1)
def get_db_settings() -> DbSettings:
    """Загружает настройки БД отдельно от настроек API, без подключения."""
    prefix = _get_environment().value.upper()
    return DbSettings(
        host=_get_required_env(f"{prefix}_DB_HOST"),
        port=getenv(f"{prefix}_DB_PORT") or 5432,
        dbname=_get_required_env(f"{prefix}_DB_NAME"),
        user=_get_required_env(f"{prefix}_DB_USER"),
        password=_get_required_env(f"{prefix}_DB_PASSWORD"),
        connect_timeout=getenv(f"{prefix}_DB_CONNECT_TIMEOUT") or 10,
        statement_timeout=getenv(f"{prefix}_DB_STATEMENT_TIMEOUT") or 10,
    )
