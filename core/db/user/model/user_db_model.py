"""Модель записи пользователя из БД, отдельно от контракта API."""

from dataclasses import dataclass
from decimal import Decimal


@dataclass(frozen=True)
class UserDbModel:
    """Запись person. Пол: MALE = 1, FEMALE = 0.

    sex сохраняется без преобразования: bool для BOOLEAN либо числовые 0/1.
    """

    id: int
    age: int
    first_name: str
    money: Decimal
    second_name: str
    sex: bool | int
    house_id: int | None
