"""Формирует HTTP-логи и вложения Allure, маскируя секреты."""

import json
import logging
from collections.abc import Mapping

import allure
from requests import Response

SENSITIVE_HEADERS = {
    "authorization",
    "cookie",
    "set-cookie",
    "x-api-key",
}

SENSITIVE_JSON_FIELDS = {
    "password",
    "access_token",
    "refresh_token",
    "token",
}

logger = logging.getLogger("api")


def mask_headers(headers: Mapping[str, str]) -> dict[str, str]:
    """Скрывает значения заголовков из SENSITIVE_HEADERS."""
    return {
        name: "***" if name.lower() in SENSITIVE_HEADERS else value
        for name, value in headers.items()
    }


def mask_json(data: object) -> object:
    """Рекурсивно скрывает значения полей из SENSITIVE_JSON_FIELDS."""
    if isinstance(data, dict):
        return {
            key: (
                "***"
                if key.lower() in SENSITIVE_JSON_FIELDS
                else mask_json(value)
            )
            for key, value in data.items()
        }

    if isinstance(data, list):
        return [mask_json(item) for item in data]

    return data


def format_body(body: str | bytes | None) -> str:
    """Форматирует и маскирует JSON, остальные тела опускает."""
    if body is None or body == "" or body == b"":
        return "<empty>"

    try:
        data = json.loads(body)
    except (json.JSONDecodeError, UnicodeDecodeError):
        return "<non-JSON body omitted>"

    masked_data = mask_json(data)

    return json.dumps(
        masked_data,
        indent=4,
        ensure_ascii=False
    )


def report_http_exchange(response: Response) -> None:
    """Записывает запрос и ответ в лог и текстовое вложение Allure.

    Показывает метод, URL, заголовки, JSON-тела и статус.
    Маскирует известные секретные поля и заголовки.
    Параметры URL передаются без маскирования.
    Исходные запрос и ответ не изменяются и не проверяются.
    """
    request = response.request

    request_headers = json.dumps(
        mask_headers(request.headers),
        indent=4,
        ensure_ascii=False,
    )
    response_headers = json.dumps(
        mask_headers(response.headers),
        indent=4,
        ensure_ascii=False,
    )

    request_body = format_body(request.body)
    response_body = format_body(response.content)

    report = (
        f"Request: {request.method} {request.url}\n\n"
        f"Request headers:\n{request_headers}\n\n"
        f"Request body:\n{request_body}\n\n"
        f"Response status: {response.status_code}\n\n"
        f"Response headers:\n{response_headers}\n\n"
        f"Response body:\n{response_body}"
    )

    logger.info("\n%s", report)

    allure.attach(
        body=report,
        name=f"HTTP {request.method} — {response.status_code}",
        attachment_type=allure.attachment_type.TEXT,
    )
