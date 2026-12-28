"""Общие проверки ответов API, используемые клиентами ресурсов."""

from requests import Response

from utils.assertions import assert_equal


def assert_status_code(response: Response, expected_status: int) -> None:
    """Проверяет статус, сообщая ожидаемое и фактическое значения."""
    assert_equal(response.status_code, expected_status, "HTTP-статус")
