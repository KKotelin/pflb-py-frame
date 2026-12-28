"""Клиент чтения пользователей из БД."""

import allure

from db.base_db_client import BaseDbClient
from db.user.model.user_db_model import UserDbModel
from db.user.query import user_queries


class UserDbClient(BaseDbClient):
    def get_by_id(self, user_id: int) -> UserDbModel:
        """Возвращает запись person по ID; падает, если пользователь отсутствует."""
        with allure.step("Получить пользователя из БД по ID"):
            row = self.fetch_one(user_queries.GET_BY_ID, (user_id,))
            assert row is not None, (
                f"Пользователь {user_id} отсутствует в таблице person"
            )
            return UserDbModel(**row)
