from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    HttpUrl,
    SecretStr,
    field_validator,
)

from config.environment import Environment


class BaseConfigModel(BaseModel):
    model_config = ConfigDict(
        frozen=True,
        extra="forbid",
        hide_input_in_errors=True,
    )


class UserCredentials(BaseConfigModel):
    username: str = Field(min_length=1)
    password: SecretStr = Field(min_length=1)


class ApiSettings(BaseConfigModel):
    base_url: str
    timeout: int = Field(default=10, gt=0)

    @field_validator("base_url")
    @classmethod
    def validate_base_url(cls, value: str) -> str:
        HttpUrl(value)
        return value


class DbSettings(BaseConfigModel):
    host: str = Field(min_length=1)
    port: int = Field(default=5432, gt=0, le=65535)
    dbname: str = Field(min_length=1)
    user: str = Field(min_length=1)
    password: SecretStr = Field(min_length=1)
    connect_timeout: int = Field(default=10, gt=0)
    statement_timeout: int = Field(default=10, gt=0)


class Settings(BaseConfigModel):
    env: Environment
    api: ApiSettings
    auth: UserCredentials
