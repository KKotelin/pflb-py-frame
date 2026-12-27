from pydantic import BaseModel, ConfigDict, Field


class AuthRequest(BaseModel):

    model_config = ConfigDict(
        frozen=True, extra="forbid", hide_input_in_errors=True,
    )

    username: str
    password: str = Field(min_length=1, repr=False)
