# Консольный HTTP-тестер (API)

Небольшой проект для ручного тестирования HTTP-запросов из консоли. Поддерживает произвольные GET-запросы, справочник стран (REST Countries) и случайное фото собаки (Dog CEO API).

Стек: **Python 3.10+**, **requests**, **colorama**.

---

## Структура проекта

```
API/
├── main.py           # Точка входа, интерактивное меню
├── http_client.py    # Базовый HTTP-слой (GET + проверка статуса)
├── http_test.py      # Запросы с выводом ответа в консоль
├── country_info.py   # Цветной вывод информации о стране
├── requirement.txt   # Зависимости
├── .venv/            # Виртуальное окружение проекта
└── README.md
```

---

## Установка

### 1. Перейти в каталог проекта

```powershell
cd API
```

### 2. Создать виртуальное окружение

```powershell
python -m venv .venv
```

### 3. Установить зависимости

```powershell
.venv\Scripts\pip install -r requirement.txt
```

Зависимости:
- `requests` — HTTP-запросы
- `colorama` — цветной вывод в консоли (Windows)

### 4. (Опционально) Активировать venv

```powershell
.venv\Scripts\Activate.ps1
```

---

## Команды запуска

Все команды выполняются из каталога `API`.

### Основное приложение (меню)

```powershell
.venv\Scripts\python main.py
```

### Справочник стран (отдельно)

```powershell
.venv\Scripts\python country_info.py
```

### Запуск через общий venv родительского каталога

Если зависимости установлены в `Cursor\.venv`:

```powershell
..\.venv\Scripts\python main.py
```

или с полным путём:

```powershell
& C:\Users\Михаил\Desktop\Cursor\.venv\Scripts\python.exe main.py
```

> **Важно:** запускайте через тот venv, в котором установлены `requests` и `colorama`. Иначе будет `ModuleNotFoundError`.

---

## Меню `main.py`

| Пункт | Действие |
|-------|----------|
| **1** | Произвольный GET-запрос (URL по умолчанию: `https://httpbin.org/get`) |
| **2** | Информация о стране — ввод названия, цветной вывод |
| **3** | Случайная собака — `https://dog.ceo/api/breeds/image/random` |
| **0** | Выход |

После запросов (пункты 1 и 3) в консоль выводятся статус, заголовки и тело ответа.

---

## Модули

### `http_client.py`

Базовый HTTP-слой:

```python
from http_client import get, check_status

response = get("https://httpbin.org/get", params={"hello": "world"}, timeout=10)
```

- `get(url, params=None, timeout=10, check=True)` — GET с проверкой статуса 2xx
- `check_status(response)` — `raise_for_status()` при ошибке

### `http_test.py`

Обёртка для отладки: запрос + печать ответа в консоль.

- `send_get(url, params=..., timeout=10)`
- `send_post(url, json_data=..., timeout=10)`
- `print_response(response)`

### `country_info.py`

Запрос к [REST Countries API](https://restcountries.com/) и цветной вывод:

- столица, регион, население, площадь
- языки, валюта, часовые пояса, границы
- ссылки на флаг и карту

```python
from country_info import show_country

show_country("Russia")
```

---

## Примеры использования

### Произвольный GET

1. Запустите `main.py`
2. Выберите **1**
3. Введите URL или нажмите Enter для значения по умолчанию
4. При необходимости укажите query-параметры в JSON: `{"name": "test"}`

### Страна

1. Выберите **2**
2. Введите название, например: `Russia`, `Germany`, `Japan`
3. Получите форматированную карточку страны

### Случайная собака

1. Выберите **3**
2. В ответе будет JSON со ссылкой на изображение

---

## Типичные ошибки

| Ошибка | Причина | Решение |
|--------|---------|---------|
| `ModuleNotFoundError: requests` | Пакеты не установлены или неверный Python | `pip install -r requirement.txt`, запуск через `.venv\Scripts\python` |
| `ModuleNotFoundError: colorama` | Не установлен colorama | `pip install -r requirement.txt` |
| `ConnectTimeout` / таймаут | Нет интернета или API недоступен | Проверьте сеть, повторите позже |
| `HTTP 404` | Неверный URL или страна не найдена | Проверьте адрес / название страны |
| Кракозябры в консоли | Кодировка Windows | Скрипт вызывает `sys.stdout.reconfigure(encoding="utf-8")` при запуске |

---

## Внешние API

| Сервис | URL | Использование |
|--------|-----|---------------|
| httpbin | `https://httpbin.org/get` | Тестовый GET по умолчанию |
| REST Countries | `https://restcountries.com/v3.1/name/{country}` | Справочник стран |
| Dog CEO | `https://dog.ceo/api/breeds/image/random` | Случайное фото собаки |
