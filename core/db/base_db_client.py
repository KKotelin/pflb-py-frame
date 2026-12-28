import logging
from typing import Any

from psycopg import Connection


logger = logging.getLogger(__name__)


class BaseDbClient:

    def __init__(self, connection: Connection[dict[str, Any]]) -> None:
        self.connection = connection

    def fetch_one(
        self,
        query: str,
        params: tuple[Any, ...] | None = None,
    ) -> dict[str, Any] | None:
        logger.info("SQL: %s", query)
        with self.connection.cursor() as cursor:
            cursor.execute(query, params)
            return cursor.fetchone()

    def fetch_all(
        self,
        query: str,
        params: tuple[Any, ...] | None = None,
    ) -> list[dict[str, Any]]:
        logger.info("SQL: %s", query)
        with self.connection.cursor() as cursor:
            cursor.execute(query, params)
            return cursor.fetchall()
