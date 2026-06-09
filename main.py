"""
Консольный тестер HTTP-запросов.

Запуск:
    python main.py
"""

from __future__ import annotations

import json
import sys

import requests

from country_info import show_country
from http_test import send_get

DEFAULT_URL = "https://httpbin.org/get"
RANDOM_DOG_URL = "https://dog.ceo/api/breeds/image/random"


def _read_url(default: str) -> str:
    url = input(f"URL [{default}]: ").strip()
    return url or default


def _read_json_field(prompt: str) -> dict | None:
    raw = input(prompt).strip()
    if not raw:
        return None
    try:
        parsed = json.loads(raw)
    except json.JSONDecodeError as error:
        raise ValueError(f"Некорректный JSON: {error}") from error
    if not isinstance(parsed, dict):
        raise ValueError('Ожидается JSON-объект, например: {"key": "value"}')
    return parsed


def run_custom_get() -> None:
    """Произвольный GET-запрос."""
    url = _read_url(DEFAULT_URL)
    params = _read_json_field("Query-параметры (JSON, Enter — пропустить): ")
    send_get(url, params=params)


def run_country() -> None:
    """Информация о стране с цветным выводом."""
    country = input("Название страны: ").strip()
    if not country:
        raise ValueError("Введите название страны")
    show_country(country)


def run_random_dog() -> None:
    """GET-запрос случайного изображения собаки."""
    send_get(RANDOM_DOG_URL)


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    print("Тестовый HTTP-клиент. Введите 0 для выхода.\n")

    actions = {
        "1": ("GET (произвольный)", run_custom_get),
        "2": ("Страна", run_country),
        "3": ("Случайная собака", run_random_dog),
    }

    while True:
        print("\n1 — GET-запрос (произвольный)")
        print("2 — Страна")
        print("3 — Случайная собака")
        print("0 — выход")

        choice = input("Выбор: ").strip()

        if choice == "0":
            print("Выход.")
            break

        action = actions.get(choice)
        if action is None:
            print("Неизвестный пункт меню.")
            continue

        name, handler = action
        try:
            handler()
        except requests.RequestException as error:
            print(f"Ошибка запроса ({name}): {error}")
        except ValueError as error:
            print(f"Ошибка ввода: {error}")


if __name__ == "__main__":
    main()
