# Тесты с TestClient

Руководство для студента: как проверять эндпоинты FastAPI **автоматически**, без запуска браузера и без ручного ввода в Postman для каждого изменения.

---

## Зачем автотесты API

- **Регрессии:** после правки кода сразу видно, сломался ли контракт API.
- **Документация исполняемая:** тесты показывают, как API ожидает запросы и что возвращает.
- **Рефакторинг:** можно менять внутренности, пока тесты зелёные.

---

## TestClient: что это

**TestClient** (из `starlette.testclient`, в FastAPI обычно импортируют из `fastapi.testclient`) отправляет запросы **в память** к вашему ASGI-приложению через тот же стек, что и реальный сервер, но **без открытия сетевого порта**.

```python
from fastapi import FastAPI
from fastapi.testclient import TestClient

app = FastAPI()

@app.get("/hello")
def hello():
    return {"msg": "ok"}

client = TestClient(app)

def test_hello():
    response = client.get("/hello")
    assert response.status_code == 200
    assert response.json() == {"msg": "ok"}
```

Запуск: обычно **pytest** (`pytest tests/`).

---

## Что проверять

| Аспект | Пример |
|--------|--------|
| Код ответа | `response.status_code == 201` |
| JSON | `response.json()` и сравнение с ожидаемым dict |
| Заголовки | `response.headers["location"]` при редиректах |
| Ошибки валидации | `422` и структура `response.json()["detail"]` |

---

## Запросы с телом и заголовками

```python
def test_create_item():
    r = client.post(
        "/items/",
        json={"name": "Book", "price": 9.99},
        headers={"X-Request-Id": "test-1"},
    )
    assert r.status_code == 200
```

`json=` сериализует dict в JSON и выставляет `Content-Type`.

---

## Фикстуры pytest

Чтобы не создавать `TestClient` в каждом тесте:

```python
import pytest
from fastapi.testclient import TestClient
from main import app

@pytest.fixture
def client():
    return TestClient(app)

def test_root(client):
    assert client.get("/").status_code == 200
```

---

## Подмена зависимостей (dependency overrides)

Чтобы **не подключаться к настоящей БД** и **не ходить во внешние сервисы**:

```python
from fastapi import FastAPI, Depends

app = FastAPI()

def get_db():
    raise RuntimeError("не вызывать в тестах напрямую")

def fake_db():
    return {"fake": True}

app.dependency_overrides[get_db] = fake_db

client = TestClient(app)
```

После теста полезно **очищать** overrides: `app.dependency_overrides.clear()`, чтобы не влиять на другие тесты (или использовать фикстуру с yield).

Так же подменяют **авторизацию**: вместо реального `get_current_user` подставляют функцию, возвращающую тестового пользователя.

---

## Async-тесты

Для приложений с чисто async-логикой иногда используют **httpx.AsyncClient** с **ASGITransport** и **pytest-asyncio**, чтобы писать `async def` тесты. Для учебного курса **TestClient** чаще достаточно: он синхронный и проще в освоении.

---

## Типичные ошибки студентов

1. Импорт **не того** `app` — тестируется старое/пустое приложение без роутеров.
2. Забыли **`include_router`** в тестовом приложении — маршруты 404.
3. Сравнивают JSON с **лишними полями** (даты в ISO-формате) — нужно сравнивать осмысленно или проверять ключи по отдельности.

---

## Мини-чеклист

- [ ] `pytest` установлен в dev-зависимостях.
- [ ] Один модуль `tests/test_api.py` или разбиение по областям.
- [ ] Хотя бы: успешный сценарий + ошибка валидации (422).
- [ ] Подмена БД через `dependency_overrides` для изоляции.

---

## Что почитать дальше

- [FastAPI Testing](https://fastapi.tiangolo.com/tutorial/testing/).
- Документация Starlette про TestClient.
- Следующий блок: `05-deploy-docker-nginx-paas` — выкладка в продакшен.
