# Теория: FastAPI (Python)

Краткий конспект для изучения фреймворка **FastAPI** — современного асинхронного веб-фреймворка для построения API на Python.

### Руководство по темам (отдельные папки)

Подробные учебные тексты — в подпапках `theory/`; в каждой папке файл `README.md`:

| № | Тема | Папка |
|---|------|--------|
| 0 | Контекст для полного понимания (HTTP, типы, Pydantic, Starlette, ASGI, OpenAPI, безопасность, наблюдаемость, сравнение с другими фреймворками) | [`00-kontekst-dlya-polnogo-ponimaniya`](00-kontekst-dlya-polnogo-ponimaniya/README.md) |
| 1 | Path / Query / Body и модели Pydantic | [`01-path-query-body-pydantic`](01-path-query-body-pydantic/README.md) |
| 2 | Depends и `APIRouter` (структура проекта) | [`02-depends-apirouter`](02-depends-apirouter/README.md) |
| 3 | Async и драйвер БД | [`03-async-database`](03-async-database/README.md) |
| 4 | Тесты с TestClient | [`04-testing-testclient`](04-testing-testclient/README.md) |
| 5 | Деплой: Docker, Uvicorn, Nginx, PaaS | [`05-deploy-docker-nginx-paas`](05-deploy-docker-nginx-paas/README.md) |

Рекомендуемый порядок: раздел **0** можно читать **параллельно** с конспектом ниже или с разделами **1–5** — он даёт общую «картину»; разделы **1–5** — по номеру.

---

## 1. Что такое FastAPI

**FastAPI** — фреймворк для создания **REST API** и веб-сервисов. Он построен поверх **Starlette** (ASGI) и **Pydantic** (валидация данных).

**Основные идеи:**

- Объявляете типы параметров и тела запроса — фреймворк **валидирует вход**, **сериализует ответ** и **генерирует OpenAPI** (Swagger/ReDoc).
- Поддержка **async/await** для неблокирующей работы с БД и HTTP-клиентами.
- Высокая производительность на уровне Node.js и Go в типичных бенчмарках (зависит от сценария).

**Типичное применение:** микросервисы, BFF, внутренние API, прототипы, интеграции.

### Преимущества (как на учебном слайде)

1. **Типизация как архитектура** — аннотации типов задают не только «подсказки для IDE», а контракт API: валидация входа (через Pydantic), сериализация ответа и единая схема для документации. Меньше расхождений между кодом и реальным поведением эндпоинтов.

2. **Асинхронность из коробки** — приложение строится на ASGI (Starlette): можно писать `async def` и `await` для I/O (БД, HTTP-клиенты), не меняя модель фреймворка. Синхронные функции тоже поддерживаются (выполняются в пуле потоков).

3. **Автоматическая документация** — по типам и моделям генерируется **OpenAPI**; в браузере доступны интерактивные **Swagger UI** (`/docs`) и **ReDoc** (`/redoc`), плюс схема `/openapi.json`.

4. **Механизм Dependency Injection** — через `Depends` удобно подключать общие вещи: сессия БД, текущий пользователь, настройки, проверки прав. Зависимости переиспользуются и подменяются в тестах.

5. **Производительность** — в типичных бенчмарках FastAPI показывает очень высокие результаты среди Python-фреймворков и сопоставим с Node.js и Go (итог зависит от сценария, железа и того, что именно измеряют).

---

## 2. ASGI и отличие от WSGI

- **WSGI** (например, Flask, старый Django) — один запрос → один вызов синхронной функции; асинхронность внутри приложения ограничена.
- **ASGI** — асинхронный интерфейс: приложение может обрабатывать WebSocket, long polling, `async def` эндпоинты.

FastAPI — **ASGI**-приложение. Запуск через **Uvicorn** или **Hypercorn**.

```text
Клиент → Uvicorn (ASGI server) → FastAPI (приложение) → ваш код
```

---

## 3. Минимальное приложение

```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Hello"}
```

- Экземпляр `FastAPI()` — корневое приложение.
- Декоратор `@app.get("/path")` связывает HTTP-метод и путь с функцией (**маршрут**, **route**).
- Возвращаемый dict/list/Pydantic-модель превращается в JSON (по умолчанию).

---

## 4. Параметры пути и запроса

### Path parameters

```python
@app.get("/items/{item_id}")
def read_item(item_id: int):
    return {"item_id": item_id}
```

Тип `int` заставит FastAPI **преобразовать** сегмент URL в число и отдать **422**, если строка не число.

### Query parameters

Параметры функции, не входящие в путь, считаются **query** (`?skip=0&limit=10`):

```python
@app.get("/items/")
def list_items(skip: int = 0, limit: int = 10):
    return {"skip": skip, "limit": limit}
```

Можно задавать значения по умолчанию, `Optional`, обязательные поля без default и т.д.

---

## 5. Тело запроса (Body) и Pydantic

Для POST/PUT/PATCH обычно передают **JSON-тело**. Модели описывают через **Pydantic** (`BaseModel`):

```python
from pydantic import BaseModel

class Item(BaseModel):
    name: str
    price: float
    is_offer: bool | None = None

@app.post("/items/")
def create_item(item: Item):
    return item
```

- Автоматическая **валидация** типов и вложенных структур.
- Ошибки валидации → ответ **422 Unprocessable Entity** с деталями.

**Несколько тел в одном запросе** — редко нужно; чаще одна модель или вложенные поля.

---

## 6. Зависимости (Dependency Injection)

**Depends** — способ вынести общую логику: БД-сессия, текущий пользователь, пагинация.

```python
from fastapi import Depends

def get_settings():
    return {"app_name": "Demo"}

@app.get("/info")
def info(settings: dict = Depends(get_settings)):
    return settings
```

Зависимости можно **цепочкой** подключать друг к другу. Удобно для тестов (подмена зависимостей).

---

## 7. Async и sync эндпоинты

- `async def` — для **await** (HTTP-клиенты `httpx`, async ORM, async Redis и т.п.).
- `def` — **синхронная** функция; Starlette выполнит её в **thread pool**, чтобы не блокировать event loop.

Правило: тяжёлая CPU-работа не должна долго выполняться в async-функции без offload в процесс/пул.

---

## 8. Ответы, статус-коды, заголовки

- Возврат модели/dict — **200 OK** по умолчанию.
- `JSONResponse`, `Response`, `HTMLResponse` — полный контроль над телом и заголовками.
- `status_code` в декораторе: `@app.post("/items/", status_code=201)`.

---

## 9. Обработка ошибок

- **`HTTPException`** — стандартный способ вернуть 4xx/5xx с телом и заголовками.
- **Exception handlers** — глобальная обработка исключений через `@app.exception_handler(SomeError)`.

---

## 10. Middleware

Код «вокруг» запроса: логирование, CORS, замер времени. В FastAPI middleware регистрируется у приложения (как у Starlette).

**CORS** — часто нужен для браузерных фронтов:

```python
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)
```

В продакшене `allow_origins` лучше сузить до конкретных доменов.

---

## 11. Документация API

После запуска приложения:

- **Swagger UI**: обычно `/docs`
- **ReDoc**: обычно `/redoc`
- **OpenAPI JSON**: `/openapi.json`

Схемы строятся из типов аннотаций и Pydantic-моделей.

---

## 12. Фоновые задачи

**BackgroundTasks** — простые задачи после формирования ответа (отправка email, очереди). Для тяжёлой фоновой работы чаще используют **Celery**, **RQ**, отдельные воркеры.

---

## 13. WebSockets

FastAPI поддерживает WebSocket-эндпоинты для чата, live-обновлений и т.д. (через Starlette).

---

## 14. Тестирование

Рекомендуется **TestClient** из `starlette.testclient` / `fastapi.testclient` — синхронные HTTP-запросы к приложению без реального сетевого порта.

---

## 15. Связка с базой данных

FastAPI **не навязывает** ORM. Типичные варианты:

- **SQLAlchemy 2.0** (sync или async), сессии через **Depends**.
- **Tortoise ORM**, **encode/databases** и др.

Паттерн: один запрос → одна сессия БД → коммит/rollback в зависимости или middleware.

---

## 16. Безопасность (кратко)

- **OAuth2** с паролем, **JWT** — есть готовые схемы и примеры в документации.
- Храните секреты в переменных окружения, не в коде.
- Используйте **HTTPS** в продакшене; ограничивайте CORS.

---

## 17. Запуск в разработке

```bash
uvicorn main:app --reload
```

`main` — файл, `app` — объект приложения. Флаг `--reload` перезапускает сервер при изменении кода.

---

## 18. Что изучать дальше по порядку

Те же темы раскрыты в виде отдельных руководств (см. таблицу в начале файла):

0. [`00-kontekst-dlya-polnogo-ponimaniya`](00-kontekst-dlya-polnogo-ponimaniya/README.md) — контекст для полного понимания  
1. [`01-path-query-body-pydantic`](01-path-query-body-pydantic/README.md)  
2. [`02-depends-apirouter`](02-depends-apirouter/README.md)  
3. [`03-async-database`](03-async-database/README.md)  
4. [`04-testing-testclient`](04-testing-testclient/README.md)  
5. [`05-deploy-docker-nginx-paas`](05-deploy-docker-nginx-paas/README.md)

---

## Полезные ссылки

- Официальная документация: https://fastapi.tiangolo.com/  
- Starlette: https://www.starlette.io/  
- Pydantic v2: https://docs.pydantic.dev/  

---

*Материал носит учебный характер; детали API смотрите в актуальной документации выбранных версий библиотек.*
