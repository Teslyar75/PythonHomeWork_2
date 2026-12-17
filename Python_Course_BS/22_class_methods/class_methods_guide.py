# Методы класса — декоратор @classmethod
# ========================================
# Теория: CLASSMETHODS.md
# Запуск: python class_methods_guide.py
#
# Этот файл для тех, кто только изучает Python и ООП.
# Читайте сверху вниз: сначала теория в комментариях, потом код, потом демо в __main__.
#
# ---------------------------------------------------------------------------
# ЧТО ТАКОЕ МЕТОД КЛАССА?
# ---------------------------------------------------------------------------
# В классе бывают три вида методов:
#
#   1) Обычный метод экземпляра:
#        def bark(self): ...
#      Первый аргумент — self (конкретный объект: rex, buddy).
#      Вызывается: rex.bark()
#
#   2) Метод класса (@classmethod):
#        @classmethod
#        def origin(cls): ...
#      Первый аргумент — cls (сам класс: Point, Date).
#      Вызывается: Point.origin()  — объекта ещё может не быть!
#
#   3) Статический метод (@staticmethod):
#        @staticmethod
#        def is_valid(s): ...
#      Нет ни self, ни cls — просто функция внутри класса.
#      См. 21_classes/static_methods_guide.py
#
# ---------------------------------------------------------------------------
# ЗАЧЕМ НУЖЕН @classmethod?
# ---------------------------------------------------------------------------
# Когда нужно:
#   — создать объект «другим способом» (из строки, из словаря, из кортежа);
#   — прочитать или изменить данные, общие для всего класса (не одного объекта).
#
# Главное отличие от __init__:
#   Point(3, 4)           — обычное создание, числа x и y
#   Point.from_tuple(...) — альтернативное создание, из кортежа
#   Point.origin()        — альтернативное создание, точка (0, 0)
#
# ---------------------------------------------------------------------------
# ЧТО ТАКОЕ cls?
# ---------------------------------------------------------------------------
# cls — это имя класса, переданное Python автоматически.
# Аналог self, но для КЛАССА, а не для объекта.
#
#   Point.origin()  →  Python вызывает  origin(cls=Point)
#   return cls(0, 0)  →  то же самое, что  Point(0, 0)
#
# Почему пишут cls(...), а не Point(...)?
#   Чтобы при наследовании Circle.origin() создавал Circle, а не Point.

# ============================================================
# 1) Базовый пример: альтернативный конструктор
# ============================================================
# «Конструктор» — способ создать объект.
# __init__ — главный конструктор.
# @classmethod — дополнительные конструкторы с понятными именами.


class Point:
    """Точка на плоскости с координатами x и y."""

    # --- Обычный конструктор (метод экземпляра) ---
    # Вызывается при Point(3, 4). self — создаваемый объект.
    def __init__(self, x: float, y: float):
        self.x = x  # атрибут экземпляра: у каждой точки свои x, y
        self.y = y

    # --- Метод класса: точка в начале координат ---
    # @classmethod говорит Python: первый аргумент — cls (класс), не self.
    # Можно вызвать БЕЗ объекта: Point.origin()
    @classmethod
    def origin(cls) -> "Point":
        """
        Создать точку (0, 0).
        cls — класс Point (или Circle, если вызвали Circle.origin()).
        """
        # cls(0, 0) вызывает __init__(self, 0, 0) и возвращает новый объект
        return cls(0, 0)

    # --- Метод класса: создать из кортежа ---
    # Удобно, когда координаты уже лежат в паре (x, y)
    @classmethod
    def from_tuple(cls, pair: tuple[float, float]) -> "Point":
        """Создать точку из кортежа, например (3, 4)."""
        x, y = pair  # распаковка кортежа: x=3, y=4
        return cls(x, y)  # то же, что Point(x, y)

    # --- Для красивого print ---
    def __str__(self) -> str:
        return f"Point({self.x}, {self.y})"


# --- Как это работает по шагам ---
#
# Строка 1: Point.origin()
#   → Python находит метод origin у класса Point
#   → передаёт cls = Point
#   → выполняется return cls(0, 0)  →  Point(0, 0)  →  __init__  →  объект
#
# Строка 2: Point.from_tuple((3, 4))
#   → pair = (3, 4), x=3, y=4
#   → return Point(3, 4)

_origin = Point.origin()              # Point(0, 0)
_from_t = Point.from_tuple((3, 4))    # Point(3, 4)

# Вызов через экземпляр тоже работает, но cls всё равно будет Point:
_p = Point(1, 1)
_same_origin = _p.origin()            # cls = Point, не «объект _p»

# ============================================================
# 2) Парсинг строки — типичный classmethod
# ============================================================
# Часто данные приходят строкой (из файла, API, ввода пользователя).
# classmethod разбирает строку и создаёт объект.


class Date:
    """Дата: год, месяц, день."""

    def __init__(self, year: int, month: int, day: int):
        self.year = year
        self.month = month
        self.day = day

    @classmethod
    def from_iso(cls, text: str) -> "Date":
        """
        Создать дату из строки формата 'YYYY-MM-DD'.
        Пример: Date.from_iso('2024-05-26')
        """
        # "2024-05-26".split("-")  →  ["2024", "05", "26"]
        parts = text.split("-")

        if len(parts) != 3:
            raise ValueError("Ожидается YYYY-MM-DD")

        # int("2024") → 2024; генератор (int(p) for p in parts) даёт три числа
        year, month, day = (int(p) for p in parts)

        # cls(year, month, day)  →  Date(2024, 5, 26)
        return cls(year, month, day)

    def __str__(self) -> str:
        # :04d — год из 4 цифр с ведущими нулями; :02d — месяц/день из 2 цифр
        return f"{self.year:04d}-{self.month:02d}-{self.day:02d}"


_d = Date.from_iso("2024-05-26")

# Сравнение двух способов создания — результат одинаковый:
#   Date(2024, 5, 26)
#   Date.from_iso("2024-05-26")

# ============================================================
# 3) Создание из словаря (dict)
# ============================================================
# JSON и многие API отдают данные как словарь {"ключ": значение}.
# from_dict удобнее, чем вручную писать User(data["username"], ...)


class User:
    def __init__(self, username: str, email: str, active: bool = True):
        self.username = username
        self.email = email
        self.active = active  # True по умолчанию в __init__

    @classmethod
    def from_dict(cls, data: dict) -> "User":
        """
        Создать User из словаря.
        data.get("active", True) — если ключа "active" нет, взять True.
        """
        return cls(
            username=data["username"],   # обязательный ключ — KeyError, если нет
            email=data["email"],
            active=data.get("active", True),
        )

    def __str__(self) -> str:
        status = "active" if self.active else "inactive"
        return f"User({self.username}, {status})"


# Пример словаря, как из JSON:
_user_data = {"username": "ivan", "email": "i@mail.ru"}
_user = User.from_dict(_user_data)

# ============================================================
# 4) Атрибуты класса и @classmethod
# ============================================================
# Атрибут КЛАССА — одна переменная на весь класс (не на каждый объект).
# env и debug ниже — общие для всех «настроек» AppConfig.
#
# cls.env в classmethod — обращение к атрибуту класса через cls.


class AppConfig:
    # Эти переменные лежат в классе, не в self
    env: str = "development"
    debug: bool = True

    @classmethod
    def is_production(cls) -> bool:
        """Проверить, production ли среда."""
        return cls.env == "production"  # cls.env то же, что AppConfig.env

    @classmethod
    def set_env(cls, env: str) -> None:
        """Изменить среду для всего класса."""
        cls.env = env  # меняет AppConfig.env для всех


# Вызов без создания объекта AppConfig(...):
AppConfig.set_env("production")
_prod_flag = AppConfig.is_production()  # True

# ============================================================
# 5) @classmethod vs @staticmethod — когда что
# ============================================================
#
# from_fahrenheit — СОЗДАЁТ объект Temperature → нужен cls → @classmethod
# celsius_to_fahrenheit — только считает число, объект не нужен → @staticmethod
#
# Подробнее про @staticmethod: 21_classes/static_methods_guide.py


class Temperature:
    """Температура в градусах Цельсия."""

    def __init__(self, celsius: float):
        self.celsius = celsius  # данные конкретного объекта

    @classmethod
    def from_fahrenheit(cls, f: float) -> "Temperature":
        """Создать объект, зная температуру в Фаренгейтах."""
        c = (f - 32) * 5 / 9  # формула перевода F → C
        return cls(c)         # новый объект Temperature(c)

    @staticmethod
    def celsius_to_fahrenheit(c: float) -> float:
        """Просто формула C → F, объект не создаётся."""
        return c * 9 / 5 + 32

    def __str__(self) -> str:
        return f"{self.celsius:.1f} C"


# 77 °F ≈ 25 °C — создаётся объект:
_t_room = Temperature.from_fahrenheit(77)

# Только число, без объекта:
# Temperature.celsius_to_fahrenheit(25)  →  77.0

# ============================================================
# 6) Наследование: cls — тот класс, с которого вызвали
# ============================================================
# Circle наследует Shape. Если вызвать Circle.anonymous(),
# cls будет Circle, и создастся Circle("unknown"), не Shape.
#
# Поэтому в classmethod пишут return cls(...), а НЕ return Shape(...).


class Shape:
    def __init__(self, name: str):
        self.name = name

    @classmethod
    def anonymous(cls) -> "Shape":
        # cls — тот класс, у которого вызвали метод
        return cls("unknown")

    def __str__(self) -> str:
        return self.name


class Circle(Shape):
    """Круг — наследник Shape. Свои методы можно добавить позже."""
    pass  # pass = «пока пусто, всё берём у Shape»


_anon_shape = Shape.anonymous()    # cls=Shape  → Shape("unknown")
_anon_circle = Circle.anonymous()  # cls=Circle → Circle("unknown")

# ============================================================
# 7) Счётчик экземпляров через classmethod
# ============================================================
# _count — атрибут класса: сколько объектов Employee уже создано.
# При каждом Employee(...) счётчик увеличивается.
# total_created() — classmethod, чтобы спросить счётчик без объекта.


class Employee:
    _count: int = 0  # один счётчик на весь класс; _ — «внутренний» по соглашению

    def __init__(self, name: str):
        self.name = name
        # Employee._count += 1  — увеличиваем общий счётчик
        Employee._count += 1

    @classmethod
    def total_created(cls) -> int:
        """Сколько объектов Employee создано за всё время."""
        return cls._count

    @classmethod
    def reset_counter(cls) -> None:
        """Обнулить счётчик (для тестов или сброса)."""
        cls._count = 0

    def __str__(self) -> str:
        return f"Employee({self.name})"


# ============================================================
# 8) Шпаргалка: какой метод выбрать
# ============================================================
#
#   | Задача                         | Что использовать      | Пример                    |
#   |--------------------------------|-----------------------|---------------------------|
#   | Работа с полями объекта        | метод с self          | account.deposit(100)      |
#   | Создать объект другим способом | @classmethod + cls    | Date.from_iso("2024-1-1") |
#   | Только проверка/формула        | @staticmethod         | Validator.is_email(s)     |
#   | Общие настройки класса         | @classmethod + cls    | AppConfig.set_env("prod") |
#
# ---------------------------------------------------------------------------
# КАК ЧИТАТЬ ВЫЗОВ Point.origin()
# ---------------------------------------------------------------------------
#   1. Point — класс (чертёж)
#   2. .origin — имя метода класса
#   3. () — вызов; Python подставит cls=Point
#   4. return cls(0, 0) — создаётся новый объект Point(0, 0)
#   5. Этот объект возвращается в переменную (_origin, p, и т.д.)


if __name__ == "__main__":
    # Блок __main__ выполняется только при запуске файла:
    #   python class_methods_guide.py
    # При import этого файла в другой — демо не запустится.

    print("=== @classmethod — демонстрация ===\n")

    print("1) Point — три способа создать точку:")
    print("   origin():     ", _origin)
    print("   from_tuple(): ", _from_t)
    print("   через объект: ", _same_origin)

    print("\n2) Date.from_iso — дата из строки:")
    print("  ", _d)

    print("\n3) User.from_dict — пользователь из словаря:")
    print("  ", _user)

    print("\n4) AppConfig — атрибуты класса:")
    print("   env =", AppConfig.env, "| is_production:", _prod_flag)

    print("\n5) Temperature.from_fahrenheit(77):")
    print("  ", _t_room)

    print("\n6) Наследование — cls создаёт правильный класс:")
    print("   Shape.anonymous(): ", _anon_shape, "| тип:", type(_anon_shape).__name__)
    print("   Circle.anonymous():", _anon_circle, "| тип:", type(_anon_circle).__name__)

    print("\n7) Employee — счётчик через classmethod:")
    e1 = Employee("Ann")
    e2 = Employee("Bob")
    print("   создано объектов:", Employee.total_created())
    print("  ", e1, "|", e2)

    print("\n--- class_methods_guide.py: конец демо ---")
    print("Совет: меняйте значения и print, перезапускайте файл и смотрите результат.")
