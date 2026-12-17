# Задачи: методы класса — `@classmethod`

Материал: [CLASSMETHODS.md](CLASSMETHODS.md), [class_methods_guide.py](class_methods_guide.py)

1. Класс **`Point`**: `__init__(x, y)`. **`@classmethod origin(cls)`** — вернуть `cls(0, 0)`. **`@classmethod from_tuple(cls, pair)`** — из `(x, y)` создать точку.

2. Класс **`Date`**: `__init__(year, month, day)`. **`@classmethod from_iso(cls, text: str)`** — разобрать `"YYYY-MM-DD"` и вернуть объект. При неверном формате — `ValueError`.

3. Класс **`Temperature`**: `__init__(celsius: float)`. **`@classmethod from_fahrenheit(cls, f: float)`** — создать объект из градусов Фаренгейта: `C = (F - 32) * 5 / 9`.

4. Класс **`Rectangle`**: `__init__(width, height)`. **`@classmethod square(cls, side: float)`** — квадрат со стороной `side` (`cls(side, side)`). При `side <= 0` — `ValueError`.

5. Класс **`Product`**: `__init__(name: str, price: float)`. **`@classmethod from_dict(cls, data: dict)`** — ключи `"name"` и `"price"`. **`@classmethod from_discount(cls, name, price, percent)`** — цена со скидкой: `price * (1 - percent / 100)`; при `percent` не в `[0, 100]` — `ValueError`.
