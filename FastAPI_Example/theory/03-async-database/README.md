# Async и драйвер базы данных

Руководство для студента: как сочетать **асинхронные** эндпоинты FastAPI с доступом к данным и какие есть варианты драйверов.

---

## Зачем async в API

**Event loop** обрабатывает много запросов, пока одни операции **ждут** ввода-вывода (сеть, диск, БД). Если код написан как `async def` и внутри используется **await** для неблокирующих операций, сервер может обслуживать другие запросы в ожидании ответа от БД.

**Важно:** `async def` без `await` «тяжёлых» библиотек даёт мало пользы; узкое место — **блокирующий** вызов внутри async-функции (например, синхронный драйвер БД без пула в неправильном месте).

---

## Два подхода в FastAPI

| Подход | Когда уместно |
|--------|----------------|
| **`async def` + async-драйвер** | Новый проект, SQLAlchemy 2 async, asyncpg, motor и т.д. |
| **`def` + синхронный драйвер** | Starlette выполнит синхронную функцию в **thread pool**, чтобы не блокировать loop (проще для учебных задач, но масштаб ограничен) |

Смешивать в одном проекте оба стиля можно, но **одна сессия БД на запрос** и предсказуемая модель жизненного цикла — обязательны.

---

## Выбор «драйвера»: что имеется в виду

Под **драйвером** обычно понимают:

1. **Библиотеку доступа к СУБД** на уровне соединений (например, `asyncpg` для PostgreSQL, `aiosqlite` для SQLite).
2. **ORM** поверх драйвера — чаще всего **SQLAlchemy 2.x** (sync или async).

FastAPI **не навязывает** ORM. Популярная связка: **PostgreSQL + asyncpg + SQLAlchemy 2 async**.

---

## Паттерн: сессия БД через Depends

Идея: **один HTTP-запрос → одна сессия → commit/rollback → закрытие**.

Упрощённая схема (конкретный API SQLAlchemy смотрите в актуальной документации):

```python
from collections.abc import AsyncGenerator
from fastapi import Depends

async def get_session() -> AsyncGenerator:
    async with async_session_factory() as session:
        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise
        finally:
            await session.close()

@app.get("/items/")
async def list_items(session = Depends(get_session)):
    # result = await session.execute(select(Item))
    ...
```

На практике часто используют **только `yield`** и commit в сервисном слое — главное, чтобы границы сессии были ясны.

---

## SQLAlchemy 2: async кратко

- Создаётся **async engine** (`create_async_engine` с URL вида `postgresql+asyncpg://...`).
- **AsyncSession** для запросов: `await session.execute(select(...))`, `await session.scalar(...)`.
- Для миграций обычно **Alembic** (отдельно от runtime приложения).

Студенту полезно пройти официальный раздел SQLAlchemy про **asyncio** и примеры с FastAPI в документации FastAPI.

---

## Другие варианты (ориентиры)

| Стек | Комментарий |
|------|-------------|
| **SQLite + aiosqlite** | Удобно для обучения и тестов; продакшен на SQLite возможен для малых нагрузок с осторожностью |
| **Tortoise ORM** | Async ORM, другой стиль, чем SQLAlchemy |
| **databases** + raw SQL | Лёгкий слой поверх async-драйвера |
| **Motor** | Async для MongoDB |

Выбор зависит от курса и требований; для рынка труда чаще встречают **PostgreSQL + SQLAlchemy 2**.

---

## Ошибки, которые ломают async

1. **Синхронный запрос к БД внутри `async def` без выноса в thread** — блокирует event loop на всё время запроса.
2. **Общая глобальная сессия** на все запросы — гонки и нарушение изоляции транзакций.
3. **Забыли await** у async-метода сессии — получите корутину вместо результата.

---

## Мини-план для учебного проекта

1. Поднять БД (локально Docker или SQLite).
2. Описать модели таблиц (ORM или Core).
3. Реализовать `get_session` / `get_db` через **Depends** и `yield`.
4. Писать эндпоинты, которые только вызывают сервисы/репозитории с переданной сессией.

---

## Что почитать дальше

- FastAPI: [SQL Databases](https://fastapi.tiangolo.com/tutorial/sql-databases/).
- SQLAlchemy: раздел AsyncIO.
- Следующий блок: `04-testing-testclient` — как тестировать API без ручных запросов в браузере.
