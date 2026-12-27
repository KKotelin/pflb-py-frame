from typing import Any

import requests

from config.config_model import ApiSettings
from utils.http_reporting import report_http_exchange


class ApiClient:
    def __init__(
        self,
        session: requests.Session,
        settings: ApiSettings,
    ) -> None:
        self.session = session
        self.base_url = settings.base_url
        self.timeout = settings.timeout

    def get(self, path: str, **kwargs: Any) -> requests.Response:
        return self.request("GET", path, **kwargs)

    def post(self, path: str, **kwargs: Any) -> requests.Response:
        return self.request("POST", path, **kwargs)

    def put(self, path: str, **kwargs: Any) -> requests.Response:
        return self.request("PUT", path, **kwargs)

    def delete(self, path: str, **kwargs: Any) -> requests.Response:
        return self.request("DELETE", path, **kwargs)

    def request(
        self,
        method: str,
        path: str,
        **kwargs: Any,
    ) -> requests.Response:
        kwargs.setdefault("timeout", self.timeout)
        response = self.session.request(
            method=method,
            url=self._build_url(path),
            **kwargs,
        )
        report_http_exchange(response)
        return response

    def _build_url(self, path: str) -> str:
        return f"{self.base_url.rstrip('/')}/{path.lstrip('/')}"
