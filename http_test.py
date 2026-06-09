"""Тестовый модуль для ручных HTTP-запросов из консоли."""

from __future__ import annotations

import json
from typing import Any

import requests

from http_client import check_status, get as http_get


def print_response(response: requests.Response) -> None:
    """Выводит статус, заголовки и тело ответа."""
    print(f"\n--- {response.request.method} {response.url} ---")
    print(f"Статус: {response.status_code}")

    if response.headers:
        print("Заголовки ответа:")
        for key, value in response.headers.items():
            print(f"  {key}: {value}")

    print("\nТело ответа:")
    content_type = response.headers.get("Content-Type", "")
    if "application/json" in content_type:
        try:
            print(json.dumps(response.json(), ensure_ascii=False, indent=2))
            return
        except ValueError:
            pass
    print(response.text or "<пусто>")


def send_get(
    url: str,
    *,
    params: dict[str, Any] | None = None,
    headers: dict[str, str] | None = None,
    timeout: float = 10,
) -> requests.Response:
    """Выполняет GET-запрос к указанному URL."""
    response = http_get(url, params=params, headers=headers, timeout=timeout)
    print_response(response)
    return response


def send_post(
    url: str,
    *,
    json_data: dict[str, Any] | None = None,
    data: dict[str, Any] | None = None,
    headers: dict[str, str] | None = None,
    timeout: float = 10,
) -> requests.Response:
    """Выполняет POST-запрос к указанному URL."""
    response = requests.post(
        url,
        json=json_data,
        data=data,
        headers=headers,
        timeout=timeout,
    )
    check_status(response)
    print_response(response)
    return response
