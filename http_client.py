"""HTTP-клиент: обёртка над requests с проверкой статуса."""

from __future__ import annotations

from typing import Any

import requests


def check_status(response: requests.Response) -> None:
    """Проверяет, что HTTP-статус ответа успешный (2xx)."""
    response.raise_for_status()


def get(
    url: str,
    params: dict[str, Any] | None = None,
    *,
    headers: dict[str, str] | None = None,
    timeout: float = 10,
    check: bool = True,
) -> requests.Response:
    """
    Выполняет GET-запрос.

    Args:
        url: Адрес запроса.
        params: Query-параметры.
        headers: Заголовки запроса.
        timeout: Таймаут в секундах.
        check: Проверять ли статус ответа (raise_for_status).
    """
    response = requests.get(url, params=params, headers=headers, timeout=timeout)
    if check:
        check_status(response)
    return response
