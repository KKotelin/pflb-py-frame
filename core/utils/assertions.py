from typing import Any

import allure


def assert_equal(actual: Any, expected: Any, description: str) -> None:
    message = f"{description}: ожидается {expected!r}, получено {actual!r}"
    with allure.step(f"Проверить {description}"):
        allure.attach(
            body=(
                f"ОР: {expected!r}\n"
                f"ФР: {actual!r}"
            ),
            name="ОР и ФР",
            attachment_type=allure.attachment_type.TEXT,
        )
        assert actual == expected, message
