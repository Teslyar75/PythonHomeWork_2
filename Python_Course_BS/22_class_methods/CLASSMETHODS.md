# Методы класса — декоратор `@classmethod`

Отдельный модуль курса. Продолжение темы ООП после [21_classes](../21_classes/CLASSES.md).

## Файлы

| Файл | Содержание |
|------|------------|
| [class_methods_guide.py](class_methods_guide.py) | Конспект с примерами и комментариями |
| [TASKS.md](TASKS.md) | Задачи |
| [solutions.py](solutions.py) | Решения |

См. также: [static_methods_guide.py](../21_classes/static_methods_guide.py) — `@staticmethod`.

Запуск: `python class_methods_guide.py`

---

## Что такое `@classmethod`

**Метод класса** — функция внутри класса с декоратором `@classmethod`. Первый параметр — **`cls`** (сам класс, не экземпляр).

```python
class Point:
    def __init__(self, x, y):
        self.x, self.y = x, y

    @classmethod
    def origin(cls):
        return cls(0, 0)   # создать объект через cls(...)
```

Вызов:

```python
p = Point.origin()   # Point(0, 0)
```

Python передаёт **`Point`** как `cls`. Если метод вызвать у подкласса, в `cls` попадёт **подкласс** — это важно при наследовании.

---

## Три вида методов (сводка)

| | Метод экземпляра | `@classmethod` | `@staticmethod` |
|---|------------------|----------------|-----------------|
| Первый аргумент | `self` | `cls` | — |
| Доступ к полям объекта | да | нет | нет |
| Создание `cls(...)` | через `self.__class__` | да | нет |
| Чтение атрибутов класса | через `self` / имя класса | через `cls` | только если указать класс явно |
| Типичное применение | поведение объекта | фабрики, альтернативные конструкторы | утилиты без cls |

---

## Зачем нужен `@classmethod`

### 1. Альтернативные конструкторы

Разные способы создать объект того же класса:

```python
Date(2024, 5, 26)
Date.from_iso("2024-05-26")
Date.today()
```

Внутри classmethod вызывают **`return cls(...)`**, а не жёстко `return Date(...)`, чтобы наследники работали корректно.

### 2. Работа с атрибутами класса

```python
class Config:
    env = "dev"

    @classmethod
    def is_production(cls) -> bool:
        return cls.env == "prod"
```

### 3. Фабрики и парсинг

Создание объекта из строки, словаря, JSON:

```python
User.from_dict({"name": "Ann", "age": 30})
```

---

## Вызов через класс и через экземпляр

```python
Point.origin()      # cls = Point
p = Point(1, 2)
p.origin()          # cls всё равно Point, не «объект p»
```

`cls` — **класс**, через который вызвали метод, а не `self`.

---

## Наследование и `cls`

```python
class Animal:
    @classmethod
    def create_default(cls):
        return cls("unknown")

class Dog(Animal):
    def __init__(self, name):
        self.name = name

Dog.create_default()   # cls = Dog → создаётся Dog, не Animal
```

Поэтому в classmethod пишут **`cls(...)`**, а не **`Animal(...)`**.

---

## `@classmethod` vs `@staticmethod`

| Ситуация | Выбор |
|----------|--------|
| Нужно вызвать `cls(...)` или читать атрибуты класса | `@classmethod` |
| Только вычисление по аргументам, cls не нужен | `@staticmethod` |
| Нужны поля конкретного объекта | обычный метод с `self` |

---

## Задания

См. [TASKS.md](TASKS.md).
