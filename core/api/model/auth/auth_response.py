from typing import Annotated

from pydantic import BaseModel, ConfigDict, Field, StringConstraints


class AuthResponse(BaseModel):
    model_config = ConfigDict(
        frozen=True, extra="forbid", hide_input_in_errors=True,
    )

    access_token: Annotated[
        str,
        StringConstraints(strip_whitespace=True, min_length=1),
    ] = Field(repr=False)
