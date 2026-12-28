from requests import Response

from utils.assertions import assert_equal


def assert_status_code(response: Response, expected_status: int) -> None:
    assert_equal(response.status_code, expected_status, "HTTP-статус")
