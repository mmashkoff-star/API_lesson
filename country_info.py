"""
Красивый цветной вывод информации о стране (REST Countries API).

Запуск отдельно:
    python country_info.py
"""

from __future__ import annotations

import sys
from typing import Any
from urllib.parse import quote

import requests
from colorama import Fore, Style, init

from http_client import check_status, get as http_get

COUNTRY_API_URL = "https://restcountries.com/v3.1/name/{country}"

init(autoreset=True)

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def _format_number(value: int | float) -> str:
    if isinstance(value, float) and value.is_integer():
        value = int(value)
    return f"{value:,}".replace(",", " ")


def _join_values(items: list[str] | None, empty: str = "—") -> str:
    if not items:
        return empty
    return ", ".join(items)


def _format_languages(languages: dict[str, str] | None) -> str:
    if not languages:
        return "—"
    return ", ".join(languages.values())


def _format_currencies(currencies: dict[str, dict[str, str]] | None) -> str:
    if not currencies:
        return "—"
    parts: list[str] = []
    for code, info in currencies.items():
        symbol = info.get("symbol", "")
        name = info.get("name", "")
        parts.append(f"{name} ({code}, {symbol})" if symbol else f"{name} ({code})")
    return ", ".join(parts)


def _format_timezones(timezones: list[str] | None) -> str:
    if not timezones:
        return "—"
    if len(timezones) <= 4:
        return ", ".join(timezones)
    return ", ".join(timezones[:4]) + f" … (+{len(timezones) - 4})"


def _print_line(label: str, value: str, label_color: str = Fore.YELLOW) -> None:
    print(f"  {label_color}{label:<16}{Style.RESET_ALL} {Fore.GREEN}{value}")


def _print_section(title: str) -> None:
    print(f"\n{Fore.CYAN}{Style.BRIGHT}>> {title}{Style.RESET_ALL}")


def fetch_country(country_name: str, *, timeout: float = 30) -> dict[str, Any]:
    """Загружает данные о стране по названию."""
    country_name = country_name.strip()
    if not country_name:
        raise ValueError("Введите название страны")

    url = COUNTRY_API_URL.format(country=quote(country_name))
    response = http_get(url, timeout=timeout, check=False)

    if response.status_code == 404:
        raise ValueError(f"Страна «{country_name}» не найдена")
    check_status(response)

    data = response.json()
    if not isinstance(data, list) or not data:
        raise ValueError(f"Не удалось получить данные о стране «{country_name}»")

    return data[0]


def print_country_info(country: dict[str, Any]) -> None:
    """Выводит информацию о стране с цветным форматированием."""
    name = country.get("name", {})
    common_name = name.get("common", "—")
    official_name = name.get("official", "—")
    native = name.get("nativeName", {})
    native_rus = native.get("rus", {})
    native_common = native_rus.get("common") or native_rus.get("official")

    flag = country.get("flag", "")
    capital = _join_values(country.get("capital"))
    region = country.get("region", "—")
    subregion = country.get("subregion", "—")
    population = country.get("population")
    area = country.get("area")
    borders = _join_values(country.get("borders"), "нет сухопутных границ")
    languages = _format_languages(country.get("languages"))
    currencies = _format_currencies(country.get("currencies"))
    timezones = _format_timezones(country.get("timezones"))
    continents = _join_values(country.get("continents"))
    latlng = country.get("latlng") or []
    coordinates = f"{latlng[0]}, {latlng[1]}" if len(latlng) >= 2 else "—"

    codes = (
        f"{country.get('cca2', '—')} / {country.get('cca3', '—')} "
        f"(+{country.get('ccn3', '—')})"
    )

    print(f"\n{Fore.MAGENTA}{Style.BRIGHT}{'=' * 52}")
    title = f"  {flag}  {common_name}".strip()
    print(title)
    print(f"  {official_name}")
    if native_common and native_common != common_name:
        print(f"  {Fore.WHITE}{native_common}{Style.RESET_ALL}")
    print(f"{'=' * 52}{Style.RESET_ALL}")

    _print_section("Основное")
    _print_line("Столица:", capital)
    _print_line("Регион:", f"{region} / {subregion}")
    _print_line("Континенты:", continents)
    _print_line("Коды:", codes)

    _print_section("Население и география")
    _print_line(
        "Население:",
        _format_number(population) if population is not None else "—",
    )
    _print_line(
        "Площадь:",
        f"{_format_number(area)} км²" if area is not None else "—",
    )
    _print_line("Координаты:", coordinates)
    _print_line("Часовые пояса:", timezones)
    _print_line("Границы:", borders)

    _print_section("Культура и экономика")
    _print_line("Языки:", languages)
    _print_line("Валюта:", currencies)

    flags = country.get("flags", {})
    if flags.get("png") or flags.get("svg"):
        _print_section("Ссылки")
        if flags.get("png"):
            _print_line("Флаг (PNG):", flags["png"], Fore.YELLOW)
        if flags.get("svg"):
            _print_line("Флаг (SVG):", flags["svg"], Fore.YELLOW)

    maps = country.get("maps", {})
    if maps.get("googleMaps"):
        _print_line("Google Maps:", maps["googleMaps"], Fore.YELLOW)

    print()


def show_country(country_name: str) -> None:
    """Запрашивает страну и выводит результат."""
    country = fetch_country(country_name)
    print_country_info(country)


def main() -> None:
    print(f"{Fore.CYAN}{Style.BRIGHT}Справочник стран{Style.RESET_ALL}")
    country_name = input("Введите название страны: ").strip()

    try:
        show_country(country_name)
    except ValueError as error:
        print(f"{Fore.RED}Ошибка: {error}")
    except requests.RequestException as error:
        print(f"{Fore.RED}Ошибка запроса: {error}")


if __name__ == "__main__":
    main()
