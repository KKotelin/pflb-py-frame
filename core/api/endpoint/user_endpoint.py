from enum import StrEnum


class UserEndpoint(StrEnum):
    CREATE_USER = "user"
    UPDATE_USER = "user/{userId}"
    DELETE_USER = "user/{userId}"
