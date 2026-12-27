"""Общие проверки ответов API, используемые клиентами ресурсов."""

import allure
from requests import Response


def assert_status_code(response: Response, expected_status: int) -> None:
    """Проверяет статус, сообщая ожидаемое и фактическое значения."""
    with allure.step(f"Проверить HTTP-статус: ожидается {expected_status}"):
        if response.status_code != expected_status:
            raise AssertionError(
                f"Expected HTTP {expected_status}, "
                f"got HTTP {response.status_code}"
            )
