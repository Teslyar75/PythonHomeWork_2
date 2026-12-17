# Магические методы классов в Python (dunder methods)
# ===================================================
# Полный учебный конспект с примерами.
# Запуск: python magic_methods_guide.py
#
# Dunder = double underscore (двойное подчёркивание): __имя__
#
# Это специальные методы, которые Python вызывает автоматически при:
#   print(obj), len(obj), obj + other, obj[key], for x in obj, with obj: ...
#
# Вы обычно НЕ пишете obj.__add__(5), а используете obj + 5 —
# интерпретатор сам вызовет __add__.
#
# Подробное руководство курса: ../Magic_Methods_Guide.md
# Доп. примеры: ../15_magic_methods/magic_methods_examples.py

# ============================================================
# 1) Зачем нужны магические методы
# ============================================================
#
# Без них ваш класс — «мешок данных». С ними объект ведёт себя
# как встроенный тип: его можно печатать, сравнивать, складывать, итерировать.
#
#   print(book)     ->  book.__str__()
#   a == b          ->  a.__eq__(b)
#   v1 + v2         ->  v1.__add__(v2)
#   len(items)      ->  items.__len__()
#   shelf[0]        ->  shelf.__getitem__(0)


# ============================================================
# 2) Создание и инициализация: __new__, __init__, __del__
# ============================================================
#
# __new__(cls, ...)  — создаёт пустой объект (вызывается ПЕРВЫМ).
# __init__(self, ...) — инициализирует уже созданный объект.
# __del__(self)      — финализатор (редко; лучше with / context manager).


class Book:
    def __init__(self, title: str, author: str):
        self.title = title
        self.author = author

    # __init__ вызывается автоматически: Book("1984", "Orwell")


# __new__ переопределяют редко (Singleton, immutable subclasses и т.д.):
#
# class Singleton:
#     _instance = None
#     def __new__(cls):
#         if cls._instance is None:
#             cls._instance = super().__new__(cls)
#         return cls._instance

# ============================================================
# 3) Строковое представление: __str__ и __repr__
# ============================================================
#
# __str__  — для людей: print(obj), str(obj).
# __repr__ — для разработчика: repr(obj), интерактивная консоль.
#            Идеал: строка, похожая на код создания объекта.
#
# Если __str__ нет, print использует __repr__.


class Point:
    def __init__(self, x: float, y: float):
        self.x = x
        self.y = y

    def __str__(self) -> str:
        return f"Point({self.x}, {self.y})"

    def __repr__(self) -> str:
        return f"Point(x={self.x}, y={self.y})"


_point = Point(3, 4)
# str(_point)  -> "Point(3, 4)"
# repr(_point) -> "Point(x=3, y=4)"

# ============================================================
# 4) Сравнение: __eq__, __ne__, __lt__, ...
# ============================================================
#
# ==  -> __eq__     !=  -> __ne__ (обычно не переопределяют)
# <   -> __lt__     <=  -> __le__
# >   -> __gt__     >=  -> __ge__
#
# Достаточно __eq__ и __lt__ — остальное functools.total_ordering может дополнить.
#
# Если переопределяете __eq__, объекты по умолчанию становятся unhashable
# (нельзя класть в set/dict как ключ), пока не определите __hash__.


class Version:
    def __init__(self, major: int, minor: int):
        self.major = major
        self.minor = minor

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Version):
            return NotImplemented
        return (self.major, self.minor) == (other.major, other.minor)

    def __lt__(self, other: "Version") -> bool:
        if not isinstance(other, Version):
            return NotImplemented
        return (self.major, self.minor) < (other.major, other.minor)

    def __repr__(self) -> str:
        return f"Version({self.major}.{self.minor})"


# Version(1, 2) < Version(2, 0)  -> True

# ============================================================
# 5) Арифметика: __add__, __sub__, __mul__, __radd__, __iadd__
# ============================================================
#
# a + b  ->  a.__add__(b); если NotImplemented — b.__radd__(a)
# a += b ->  a.__iadd__(b) (если есть — in-place, иначе __add__ + присвоение)


class Vector2D:
    def __init__(self, x: float, y: float):
        self.x = x
        self.y = y

    def __add__(self, other: "Vector2D") -> "Vector2D":
        return Vector2D(self.x + other.x, self.y + other.y)

    def __sub__(self, other: "Vector2D") -> "Vector2D":
        return Vector2D(self.x - other.x, self.y - other.y)

    def __mul__(self, scalar: float) -> "Vector2D":
        if not isinstance(scalar, (int, float)):
            return NotImplemented
        return Vector2D(self.x * scalar, self.y * scalar)

    def __rmul__(self, scalar: float) -> "Vector2D":
        # 3 * v  — когда слева не Vector2D
        return self * scalar

    def __str__(self) -> str:
        return f"({self.x}, {self.y})"


_v1 = Vector2D(1, 2)
_v2 = Vector2D(3, 4)
# _v1 + _v2 -> (4, 6);  _v1 * 3 -> (3, 6);  3 * _v1 -> __rmul__

# ============================================================
# 6) Длина и индексация: __len__, __getitem__, __setitem__, __contains__
# ============================================================
#
# len(obj)     -> __len__
# obj[i]       -> __getitem__
# obj[i] = v   -> __setitem__
# x in obj     -> __contains__


class Playlist:
    def __init__(self, tracks: list[str] | None = None):
        self._tracks = list(tracks or [])

    def __len__(self) -> int:
        return len(self._tracks)

    def __getitem__(self, index: int) -> str:
        return self._tracks[index]

    def __setitem__(self, index: int, value: str) -> None:
        self._tracks[index] = value

    def __contains__(self, item: object) -> bool:
        return item in self._tracks

    def __repr__(self) -> str:
        return f"Playlist({self._tracks!r})"


_pl = Playlist(["intro", "verse", "chorus"])

# ============================================================
# 7) Итерация: __iter__ и __next__
# ============================================================
#
# for x in obj  ->  iter(obj)  -> obj.__iter__() должен вернуть итератор
# Итератор — объект с __next__() (или генератор).


class CountDown:
    def __init__(self, start: int):
        self.current = start

    def __iter__(self):
        return self  # этот объект сам итератор

    def __next__(self) -> int:
        if self.current <= 0:
            raise StopIteration
        value = self.current
        self.current -= 1
        return value


# list(CountDown(3))  -> [3, 2, 1]

# Часто __iter__ возвращает генератор:
#
# def __iter__(self):
#     for item in self._items:
#         yield item

# ============================================================
# 8) Вызов объекта: __call__
# ============================================================
#
# obj()  ->  obj.__call__(...)
# Удобно для объектов-функций, декораторов, накопления состояния.


class Multiplier:
    def __init__(self, factor: int):
        self.factor = factor
        self.times_called = 0

    def __call__(self, x: int) -> int:
        self.times_called += 1
        return x * self.factor


_double = Multiplier(2)
# _double(5) -> 10; _double.times_called -> 1

# ============================================================
# 9) Контекстный менеджер: __enter__, __exit__
# ============================================================
#
# with obj:  ->  __enter__ в начале, __exit__ в конце (даже при ошибке)


class TimerBlock:
    def __init__(self, label: str):
        self.label = label

    def __enter__(self):
        print(f"[{self.label}] start")
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        print(f"[{self.label}] end")
        return False  # False — не подавлять исключение


# with TimerBlock("job"):
#     ...

# ============================================================
# 10) Логические проверки: __bool__, __len__
# ============================================================
#
# if obj:  ->  obj.__bool__(); если нет __bool__ — __len__ (0 = ложь)


class Stack:
    def __init__(self):
        self._items: list = []

    def push(self, item) -> None:
        self._items.append(item)

    def __len__(self) -> int:
        return len(self._items)

    def __bool__(self) -> bool:
        return len(self._items) > 0

    def __repr__(self) -> str:
        return f"Stack({self._items!r})"


# bool(Stack()) -> False после __bool__

# ============================================================
# 11) Хеширование: __hash__ (кратко)
# ============================================================
#
# obj в set/dict как ключ — нужен __hash__ и согласованный __eq__.
# Если __eq__ переопределён, __hash__ часто делают None (unhashable).
#
# @dataclass(frozen=True) генерирует __hash__ автоматически.


class FrozenPoint:
    __slots__ = ("x", "y")

    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, FrozenPoint):
            return NotImplemented
        return self.x == other.x and self.y == other.y

    def __hash__(self) -> int:
        return hash((self.x, self.y))


# {FrozenPoint(1, 2), FrozenPoint(1, 2)}  -> один элемент

# ============================================================
# 12) Доступ к атрибутам: __getattr__, __setattr__ (кратко)
# ============================================================
#
# __getattr__(self, name) — только если атрибут НЕ найден обычным путём.
# __setattr__(self, name, value) — при ЛЮБОМ присвоении self.name = ...
# Используют для прокси, валидации, ORM — осторожно с рекурсией в __setattr__.


class FlexibleBag:
    def __init__(self):
        self._data: dict = {}

    def __getattr__(self, name: str):
        if name.startswith("_"):
            raise AttributeError(name)
        return self._data.get(name, None)

    def __setattr__(self, name: str, value) -> None:
        if name == "_data":
            super().__setattr__(name, value)
        else:
            if "_data" not in self.__dict__:
                super().__setattr__("_data", {})
            self._data[name] = value


# ============================================================
# 13) Таблица: операция -> метод
# ============================================================
#
#   print(x) / str(x)     __str__, иначе __repr__
#   repr(x)               __repr__
#   x == y                __eq__
#   x < y                 __lt__
#   x + y                 __add__  ;  y + x может __radd__
#   x += y                __iadd__
#   len(x)                __len__
#   x[i]                  __getitem__
#   x in s                __contains__
#   for i in x            __iter__ (+ __next__ у итератора)
#   x()                   __call__
#   with x                __enter__, __exit__
#   if x                  __bool__ или __len__
#   hash(x)               __hash__

# ============================================================
# 14) Практический мини-класс «Деньги»
# ============================================================


class Money:
    def __init__(self, amount: float, currency: str = "RUB"):
        self.amount = amount
        self.currency = currency

    def __add__(self, other: "Money") -> "Money":
        if self.currency != other.currency:
            raise ValueError("Разные валюты")
        return Money(self.amount + other.amount, self.currency)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Money):
            return NotImplemented
        return self.amount == other.amount and self.currency == other.currency

    def __str__(self) -> str:
        return f"{self.amount:.2f} {self.currency}"

    def __repr__(self) -> str:
        return f"Money({self.amount!r}, {self.currency!r})"


if __name__ == "__main__":
    print("=== Магические методы (dunder) ===\n")

    print("1) Book + __init__:", Book("1984", "Orwell").title)

    p = Point(3, 4)
    print("2) __str__ / __repr__:", str(p), "|", repr(p))

    print("3) Version:", Version(1, 0) < Version(2, 0))

    print("4) Vector:", _v1 + _v2, "|", _v1 * 3, "|", 2 * _v1)

    print("5) Playlist len:", len(_pl), "| [1]:", _pl[1], "| 'verse' in pl:", "verse" in _pl)

    print("6) CountDown:", list(CountDown(3)))

    print("7) __call__:", _double(5), "calls:", _double.times_called)

    print("8) __bool__ Stack:")
    s = Stack()
    print("   empty:", bool(s))
    s.push(1)
    print("   after push:", bool(s), s)

    fp = {FrozenPoint(1, 2), FrozenPoint(1, 2)}
    print("9) __hash__ set size:", len(fp))

    bag = FlexibleBag()
    bag.color = "red"
    print("10) __getattr__ bag.color:", bag.color)

    m1 = Money(100, "RUB")
    m2 = Money(50, "RUB")
    print("11) Money __add__:", m1 + m2)

    print("\n12) with TimerBlock:")
    with TimerBlock("demo"):
        pass

    print("\n--- magic_methods_guide.py: конец демо ---")
