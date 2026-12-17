# Depends и APIRouter: структура проекта

Руководство для студента: как выносить общую логику в **зависимости** и собирать приложение из **нескольких роутеров**.

---

## Зачем Depends (внедрение зависимостей)

В каждом эндпоинте часто повторяется одно и то же:

- открыть соединение с БД;
- прочитать токен и получить текущего пользователя;
- проверить права;
- общие настройки.

**Depends** позволяет описать это **один раз** и **подключать** к любым маршрутам. FastAPI сам вызывает зависимости, кэширует результат **в рамках одного запроса** (для одной и той же зависимости) и передаёт результат в функцию.

```python
from fastapi import Depends, FastAPI

app = FastAPI()

def pagination(skip: int = 0, limit: int = 10):
    return {"skip": skip, "limit": limit}

@app.get("/items/")
def list_items(p: dict = Depends(pagination)):
    return p
```

Здесь `pagination` — **зависимость**. Она может сама объявлять query-параметры — они появятся в OpenAPI.

### Цепочки зависимостей

Зависимость может зависеть от другой:

```python
def get_settings():
    return {"env": "dev"}

def get_db_url(settings: dict = Depends(get_settings)):
    return settings.get("database_url", "sqlite:///./app.db")
```

Порядок разрешения строится автоматически.

### `yield` и очистка ресурсов

Если нужно «сделать до запроса и закрыть после»:

```python
def get_db():
    db = create_connection()
    try:
        yield db
    finally:
        db.close()

@app.get("/rows/")
def read_rows(db = Depends(get_db)):
    ...
```

После ответа выполнится код **после** `yield` (закрытие сессии и т.д.).

---

## Зависимости на уровне приложения и роутера

- **`dependencies=[Depends(...)]`** в `FastAPI()` или `APIRouter()` — выполняются для **всех** маршрутов внутри (например, общая проверка API-ключа).
- Удобно для сквозной логики без дублирования декораторов на каждом эндпоинте.

---

## APIRouter — зачем несколько роутеров

Рост проекта приводит к сотням строк в одном файле. **APIRouter** — это «подприложение» с собственными маршрутами, которое потом **подключается** к корневому `FastAPI`.

**Плюсы:**

- разделение по доменам: `users`, `orders`, `auth`;
- общий **prefix** и **tags** для Swagger;
- переиспользование одного роутера в тестах или монтирование под разным префиксом.

### Пример структуры

```text
app/
  main.py          # создание FastAPI, include_router
  routers/
    users.py       # APIRouter с маршрутами пользователей
    items.py
```

`main.py`:

```python
from fastapi import FastAPI
from app.routers import users, items

app = FastAPI()
app.include_router(users.router, prefix="/users", tags=["users"])
app.include_router(items.router, prefix="/items", tags=["items"])
```

`users.py`:

```python
from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def list_users():
    return []

@router.get("/{user_id}")
def get_user(user_id: int):
    return {"id": user_id}
```

Итоговые пути: `/users/`, `/users/{user_id}` — префикс задаётся при `include_router`.

---

## Параметры `include_router`

| Параметр | Назначение |
|----------|------------|
| `prefix` | Общий префикс пути для всех маршрутов роутера |
| `tags` | Группировка в документации Swagger |
| `dependencies` | Зависимости для всех маршрутов этого роутера |
| `responses` | Общие описания ответов для OpenAPI |

---

## Depends + APIRouter на практике

Типичный паттерн:

1. В модуле `deps.py` — `get_current_user`, `get_db`.
2. В каждом роутере — эндпоинты с `Depends(get_db)` и при необходимости `Depends(get_current_user)`.
3. Роутер `auth` не требует пользователя; роутер `admin` — требует роль админа (отдельная зависимость).

Так **бизнес-код** эндпоинта остаётся коротким, а проверки централизованы.

---

## Переопределение зависимостей в тестах

В тестах часто **подменяют** `get_db` или `get_current_user`, чтобы не ходить в реальную БД. Это делается через `app.dependency_overrides` (подробнее в папке `04-testing-testclient`).

---

## Типичные ошибки студентов

1. **Дублирование префикса** — префикс указан и в `APIRouter(prefix=...)` и в `include_router(prefix=...)`; пути склеиваются, легко получить `/api/api/v1/...`.
2. **Забыли `include_router`** — маршруты в отдельном файле не работают, пока роутер не подключён к `app`.
3. **Путаница `router` и `app`** — декораторы `@app.get` vs `@router.get` в зависимости от файла.

---

## Мини-чеклист проекта

- [ ] Один `FastAPI()` в `main.py` (или `app/__init__.py`).
- [ ] Роутеры по областям; общие префиксы `/api/v1` при необходимости — один раз.
- [ ] Общие зависимости (БД, пользователь) — в отдельных функциях с `Depends`.
- [ ] Теги и `response_model` для читаемой документации.

---

## Что почитать дальше

- [Dependencies](https://fastapi.tiangolo.com/tutorial/dependencies/), [Sub-dependencies](https://fastapi.tiangolo.com/tutorial/dependencies/sub-dependencies/), [Bigger Applications](https://fastapi.tiangolo.com/tutorial/bigger-applications/).
- Следующий блок: `03-async-database` — асинхронность и работа с БД.
