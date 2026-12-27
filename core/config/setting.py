from functools import lru_cache
from os import getenv
from pathlib import Path

from dotenv import load_dotenv

from config.config_model import ApiSettings, Settings, UserCredentials
from config.environment import Environment


ENV_FILE = Path(__file__).resolve().parents[2] / ".env"


def _get_required_env(name: str) -> str:
    """Читает обязательную переменную или сообщает об её отсутствии."""
    value = getenv(name)
    if value is None or value == "":
        raise ValueError(f"Environment variable {name} is required")
    return value


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """Загружает, проверяет и кеширует настройки выбранного стенда.

    Переменные процесса имеют приоритет над .env.
    ENV определяет выбор DEV_* или PROD_*.
    Для переключения стенда нужен новый запуск.
    """
    load_dotenv(ENV_FILE, override=False)

    try:
        env = Environment(_get_required_env("ENV"))
    except ValueError:
        raise ValueError("ENV not found") from None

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
