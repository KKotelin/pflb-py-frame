from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field, field_serializer


class CreateUserRequest(BaseModel):
    model_config = ConfigDict(
        frozen=True,
        extra="forbid",
        populate_by_name=True,
    )

    first_name: str = Field(alias="firstName")
    second_name: str = Field(alias="secondName")
    age: int
    sex: str
    money: Decimal

    @field_serializer("money")
    def serialize_money(self, money: Decimal) -> int | float:
        if money == money.to_integral_value():
            return int(money)
        return float(money)
