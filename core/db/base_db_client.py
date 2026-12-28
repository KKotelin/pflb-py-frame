"""Общие операции получения данных из PostgreSQL."""

import logging
from typing import Any

from psycopg import Connection


logger = logging.getLogger(__name__)


class BaseDbClient:
    """Использует готовое соединение; его жизненным циклом управляет фикстура.

    SQL должен содержать только запросы чтения с плейсхолдерами %s.
    Права учётки и режим read-only задаются отдельно при подключении.
    """

    def __init__(self, connection: Connection[dict[str, Any]]) -> None:
        self.connection = connection

    def fetch_one(
        self,
        query: str,
        params: tuple[Any, ...] | None = None,
    ) -> dict[str, Any] | None:
        """Возвращает одну строку или None, если запись не найдена."""
        logger.info("SQL: %s", query)
        with self.connection.cursor() as cursor:
            cursor.execute(query, params)
            return cursor.fetchone()

    def fetch_all(
        self,
        query: str,
        params: tuple[Any, ...] | None = None,
    ) -> list[dict[str, Any]]:
        """Возвращает все строки запроса; пустой результат — пустой список."""
        logger.info("SQL: %s", query)
        with self.connection.cursor() as cursor:
            cursor.execute(query, params)
            return cursor.fetchall()
