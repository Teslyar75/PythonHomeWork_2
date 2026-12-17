# Path, Query, Body и модели Pydantic

Руководство для студента: как FastAPI разбирает HTTP-запрос и зачем нужны модели данных.

---

## Зачем это знать

Браузер или клиент отправляет **одну строку запроса** (URL + метод + заголовки + тело). Серверу нужно:

1. Вытащить **идентификаторы из пути** (например, `user_id`).
2. Прочитать **параметры строки запроса** (`?page=2&sort=name`).
3. Разобрать **тело** (JSON, form-data и т.д.).
4. **Проверить типы** и бизнес-правила до входа в «логику эндпоинта».

FastAPI делает шаги 1–4 автоматически, если вы описали **аннотации типов** и **модели Pydantic**.

---

## Path — параметры пути

**Path** — части URL между `/`, которые **меняются** от запроса к запросу.

Пример: `GET /users/42/posts/7`

- `42` и `7` — это path-параметры.

В коде они объявляются **в фигурных скобках** в декораторе и **совпадают по имени** с аргументами функции:

```python
@app.get("/users/{user_id}/posts/{post_id}")
def read_post(user_id: int, post_id: int):
    return {"user_id": user_id, "post_id": post_id}
```

**Важно:**

- Тип `int` (или `str`, `UUID` и т.д.) говорит FastAPI: «преобразуй сегмент URL к этому типу».
- Если преобразование невозможно (например, `users/abc`), клиент получит **422 Unprocessable Entity** с описанием ошибки валидации.
- Порядок объявления аргументов в функции **не обязан** совпадать с порядком в пути — сопоставление идёт **по имени**.

### Ограничения и документация через `Path`

Когда нужны минимальная длина строки, regex, заголовок в OpenAPI:

```python
from fastapi import Path

@app.get("/items/{item_id}")
def read_item(
    item_id: int = Path(..., ge=1, description="Идентификатор товара"),
):
    return {"item_id": item_id}
```

`...` (Ellipsis) означает «обязательный параметр».

---

## Query — параметры строки запроса

**Query** — то, что после `?` в URL: `GET /items?skip=0&limit=10&q=phone`.

Любой параметр функции, который **не** объявлен как path и **не** является телом (см. ниже), FastAPI считает **query-параметром**.

```python
@app.get("/items/")
def list_items(skip: int = 0, limit: int = 10, q: str | None = None):
    return {"skip": skip, "limit": limit, "q": q}
```

**Правила:**

- Есть **значение по умолчанию** — параметр **необязательный** для клиента.
- Нет default — параметр **обязательный** в query.
- Типы `list[str]`, `bool` и т.д. поддерживаются; для списков часто используют повторяющиеся ключи или один ключ с несколькими значениями (см. документацию FastAPI).

### `Query` для валидации и метаданных

```python
from fastapi import Query

@app.get("/search/")
def search(
    q: str = Query(..., min_length=1, max_length=50),
    page: int = Query(1, ge=1),
):
    return {"q": q, "page": page}
```

---

## Body — тело запроса

Для **POST**, **PUT**, **PATCH** данные часто идут в **теле** (обычно JSON).

### Одна модель Pydantic

```python
from pydantic import BaseModel

class ItemCreate(BaseModel):
    name: str
    price: float
    tags: list[str] = []

@app.post("/items/")
def create_item(item: ItemCreate):
    return item
```

FastAPI:

- Читает JSON из тела.
- Строит `ItemCreate` и валидирует поля.
- При ошибке — **422** с массивом `detail` (какое поле, какое сообщение).

### Несколько тел в одном запросе

Технически возможно передать несколько моделей, но в реальных API чаще делают **одну** модель с вложенными полями — проще для клиентов и документации.

### Form и файлы

Загрузка файлов и `application/x-www-form-urlencoded` — отдельные типы (`Form`, `File`, `UploadFile`). Для JSON API студенту достаточно помнить: **тело = Pydantic-модель или примитивы**.

---

## Pydantic: зачем модель, а не просто dict

**Pydantic v2** (в составе FastAPI) даёт:

| Возможность | Зачем |
|-------------|--------|
| Типы полей | Автопроверка и приведение (например, строка `"3.14"` к `float`, если уместно) |
| `Field()` | Ограничения, значения по умолчанию, алиасы имён JSON |
| Вложенные модели | Структурированные объекты в одном теле |
| Сериализация ответа | `model_dump()`, `model_validate()` — единый формат данных |

Пример с ограничениями:

```python
from pydantic import BaseModel, Field

class Product(BaseModel):
    name: str = Field(min_length=1, max_length=200)
    price: float = Field(gt=0, description="Цена больше нуля")
```

### Модель ответа

Можно явно указать, **что** вернуть клиенту (и что попадёт в OpenAPI):

```python
class ItemOut(BaseModel):
    id: int
    name: str

@app.get("/items/{item_id}", response_model=ItemOut)
def get_item(item_id: int):
    return {"id": item_id, "name": "Book", "secret": "hidden"}  # лишнее может отфильтроваться
```

`response_model` помогает **не отдавать лишние поля** (секреты) и приводить типы к схеме ответа.

---

## Как FastAPI решает: Path, Query или Body?

Краткая логика (упрощённо):

1. Параметр объявлен в **шаблоне пути** `{name}` → **Path**.
2. Параметр имеет тип **одна Pydantic-модель** (или специальные типы тела) → часто **Body**.
3. Примитивы с default или без — обычно **Query** (для GET и др.), если не помечены иначе.

Если что-то оказалось не тем, что вы ожидали — смотрите документацию по **Parameter types** и примеры с `Body(embed=True)` для единственного поля JSON.

---

## Типичные ошибки студентов

1. **Путаница GET и body** — у GET обычно **нет** тела в классических REST-практиках; параметры идут в query или path.
2. **Забыли тип** — без аннотации поведение может отличаться от ожидаемого.
3. **422** — это не «ошибка сервера», а **ошибка валидации входа**; читайте `detail` в ответе.
4. **Смешивание** path и query с одинаковыми именами без нужды — лучше единообразные имена в URL и в коде.

---

## Что почитать дальше

- Официально: [Query Parameters and String Validations](https://fastapi.tiangolo.com/tutorial/query-params-str-validations/), [Path Parameters](https://fastapi.tiangolo.com/tutorial/path-params/), [Body](https://fastapi.tiangolo.com/tutorial/body/), [Pydantic models](https://fastapi.tiangolo.com/tutorial/body-fields/).
- Следующий блок курса: папка `02-depends-apirouter` — зависимости и разбиение на роутеры.
