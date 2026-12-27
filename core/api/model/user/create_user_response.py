from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


class CreateUserResponse(BaseModel):
    model_config = ConfigDict(
        frozen=True,
        extra="forbid",
        populate_by_name=True,
    )

    id: int
    first_name: str = Field(alias="firstName")
    second_name: str = Field(alias="secondName")
    age: int
    sex: str
    money: Decimal
