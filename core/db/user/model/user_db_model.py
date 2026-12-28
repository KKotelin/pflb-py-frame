from dataclasses import dataclass
from decimal import Decimal


@dataclass(frozen=True)
class UserDbModel:

    id: int
    age: int
    first_name: str
    money: Decimal
    second_name: str
    sex: bool | int
    house_id: int | None
