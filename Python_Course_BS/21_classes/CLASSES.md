# Классы и объекты в Python

Модуль курса для изучения ООП. Материалы сохраняем в этой папке по мере прохождения тем.

## Файлы

| Файл | Назначение |
|------|------------|
| [classes_guide.py](classes_guide.py) | Урок 1: класс, объект, `__init__`, `self` |
| [static_methods_guide.py](static_methods_guide.py) | Урок 2: `@staticmethod` (и сравнение с другими методами) |
| [class_attributes_guide.py](class_attributes_guide.py) | Урок 3: атрибуты класса и экземпляра (полный конспект) |
| [magic_methods_guide.py](magic_methods_guide.py) | Урок 4: магические методы `__str__`, `__eq__`, `__add__`, … |
| [inheritance_guide.py](inheritance_guide.py) | Урок 5: наследование, `super()`, MRO, композиция |
| [../22_class_methods/CLASSMETHODS.md](../22_class_methods/CLASSMETHODS.md) | `@classmethod` — отдельная папка |
| [TASKS.md](TASKS.md) | Задачи для самостоятельной работы |
| [solutions.py](solutions.py) | Эталонные решения и проверки |

Связанные материалы курса:

- [python-solutions/14-classes.py](../python-solutions/14-classes.py) — короткий пример класса `Image`
- [Magic_Methods_Guide.md](../Magic_Methods_Guide.md) — расширенное руководство (дополнение к `magic_methods_guide.py`)
- [15_magic_methods](../15_magic_methods/) — практика магических методов

Запуск конспекта: `python classes_guide.py`

---

## План модуля (будем дополнять)

| Урок | Тема | Статус |
|------|------|--------|
| 1 | Класс, объект, `__init__`, `self`, методы, атрибуты | ✅ `classes_guide.py` |
| 2 | `@staticmethod`, сравнение с `self` и `@classmethod` | ✅ `static_methods_guide.py` |
| 3 | Атрибуты класса vs экземпляра, `__dict__`, наследование, ловушки | ✅ `class_attributes_guide.py` |
| 4 | Магические методы (dunder) | ✅ `magic_methods_guide.py` |
| 5 | Наследование, `super()`, MRO | ✅ `inheritance_guide.py` |
| 6 | Инкапсуляция, `@property` (углубление) | запланировано |

---

## Урок 1. Класс и объект

### Идея

- **Класс** — чертёж (описание): какие данные хранить и какие действия уметь.
- **Объект (экземпляр)** — конкретная «вещь», созданная по этому чертежу.

```python
class Dog:          # класс
    ...

rex = Dog("Рекс")   # объект (экземпляр класса Dog)
```

### `__init__` и `self`

- `__init__` — метод инициализации: вызывается при создании объекта.
- `self` — ссылка на **текущий** экземпляр (аналог `this` в C#/Java).

```python
def __init__(self, name):
    self.name = name   # атрибут экземпляра
```

### Методы

Функции внутри класса, у которых первый параметр — `self`. Вызываются через объект:

```python
rex.bark()   # Python передаёт rex как self
```

### Строковое представление

`__str__` задаёт, что покажет `print(obj)`:

```python
def __str__(self):
    return f"Dog({self.name})"
```

Подробные примеры — в `classes_guide.py`.

---

## Урок 2. Статические методы — `@staticmethod`

### Что это

**Статический метод** — функция внутри класса, которая **не получает** автоматически `self` (экземпляр) и **не получает** `cls` (класс).

```python
class MathUtils:
    @staticmethod
    def clamp(value, low, high):
        ...
```

Декоратор `@staticmethod` говорит Python: при вызове `MathUtils.clamp(1, 0, 10)` не подставляй первым аргументом объект или класс.

### Как вызывать

```python
MathUtils.clamp(150, 0, 100)   # через класс — предпочтительно
obj = MathUtils()
obj.clamp(-5, 0, 100)          # через экземпляр — тоже работает, self не используется
```

### Когда использовать

- логика **логически относится к классу**, но **не нуждается в данных объекта**;
- проверки, расчёты, утилиты: `is_valid_email`, `celsius_to_fahrenheit`, `distance(x1, y1, x2, y2)`.

### Чем отличается от других методов

| | `def method(self, ...)` | `@classmethod` | `@staticmethod` |
|---|-------------------------|----------------|-----------------|
| Первый аргумент | `self` | `cls` | нет |
| Доступ к полям объекта | да | нет | нет |
| Создание через `cls(...)` | через `self` | да | нет |
| Пример | `account.deposit(100)` | `Point.origin()` | `Point.distance(0,0,3,4)` |

### Статический метод vs функция вне класса

Оба не хранят состояние. Статический метод удобен, когда хотите **сгруппировать** утилиты под именем класса (`User.is_valid_email`) или вызывать их и как `User.is_valid_email(...)`, и из методов экземпляра внутри `__init__`.

Подробные примеры — в `static_methods_guide.py`.
