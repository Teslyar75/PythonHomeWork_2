# Задачи: классы и объекты (урок 1)

Материал: [CLASSES.md](CLASSES.md), [classes_guide.py](classes_guide.py)

1. Класс **`Greeter`**: в `__init__` сохраните `name: str`. Метод **`greet(self) -> str`** возвращает строку `"Привет, {name}!"` (с восклицательным знаком). Пример: `Greeter("Анна").greet()` → `"Привет, Анна!"`.

2. Класс **`Rectangle`**: в `__init__` — `width` и `height` (положительные числа; иначе `ValueError`). Методы **`area(self) -> float`** и **`perimeter(self) -> float`**. Метод **`__str__`** — строка вида `"Rectangle(3x4)"`.

3. Класс **`Counter`**: в `__init__` параметр `start: int = 0`, поле `value`. Методы **`increment(self, step: int = 1)`**, **`reset(self)`** (обнулить), **`get_value(self) -> int`**.

4. Класс **`Book`**: в `__init__` — `title: str`, `author: str`. Метод **`__str__`** — `"{title} — {author}"` (тире между названием и автором).

5. Класс **`Circle`**: в `__init__` — `radius > 0` (иначе `ValueError`). Метод **`area(self)`** — площадь `3.141592653589793 * radius ** 2` (можно константу вынести в атрибут класса или локальную переменную в методе).

---

## Статические методы — `@staticmethod` (урок 2)

Материал: [static_methods_guide.py](static_methods_guide.py)

6. Класс **`StringUtils`**: статический метод **`is_palindrome(s: str) -> bool`** — строка читается одинаково слева направо и справа налево (сравнивайте `s` с `s[::-1]`, регистр не менять). Примеры: `"топот"` → `True`, `"python"` → `False`.

7. Класс **`Percent`**: в `__init__` поле `value: float` (0..100). Статический метод **`from_ratio(part: float, whole: float) -> float`**: вернуть процент `(part / whole) * 100`; при `whole == 0` — `ValueError`. Метод экземпляра **`__str__`** — `"{value:.1f}%"`.

8. Класс **`Validator`**: статические методы **`is_positive(n: float) -> bool`** (`n > 0`) и **`is_non_empty(s: str) -> bool`** (`len(s) > 0`). Класс **`Product`**: в `__init__` принимает `name: str`, `price: float`; перед присвоением проверяйте через **`Validator.is_non_empty`** и **`Validator.is_positive`**, иначе `ValueError`.

9. Класс **`Geometry`**: статический метод **`rectangle_area(width: float, height: float) -> float`** и **`circle_area(radius: float) -> float`** (π = `3.141592653589793`). При неположительных аргументах — `ValueError`.
