# Статические методы класса — @staticmethod
# =========================================
# Теория: CLASSES.md (урок 2)
# Запуск: python static_methods_guide.py
#
# Три вида методов в классе Python:
#
#   | Вид              | Первый аргумент | Декоратор       | Доступ к данным        |
#   |------------------|-----------------|-----------------|------------------------|
#   | Метод экземпляра | self            | (нет)           | поля конкретного obj   |
#   | Метод класса     | cls             | @classmethod    | атрибуты класса, cls   |
#   | Статический      | нет             | @staticmethod   | не нужен self/cls      |
#
# @staticmethod — обычная функция, «положенная» внутрь класса для логической
# группировки. Она НЕ получает автоматически ни self, ни cls.

# ============================================================
# 1) Зачем нужен @staticmethod
# ============================================================
# Используйте, когда логика связана с классом по смыслу, но:
#   — не читает и не меняет поля экземпляра (self);
#   — не обращается к атрибутам класса (cls).
#
# Примеры: проверка формата, расчёт по аргументам, утилита рядом с типом.
#
# Альтернатива — функция на уровне модуля (def вне class). Статический метод
# удобен, когда хотите вызвать: MathUtils.clamp(...) или obj.clamp(...).


class MathUtils:
    """Вспомогательные вычисления — не хранят состояние."""

    @staticmethod
    def clamp(value: float, low: float, high: float) -> float:
        """Ограничить value отрезком [low, high]."""
        if low > high:
            raise ValueError("low не может быть больше high")
        if value < low:
            return low
        if value > high:
            return high
        return value

    @staticmethod
    def is_even(n: int) -> bool:
        return n % 2 == 0


# Вызов через имя класса (обычный способ):
_clamped = MathUtils.clamp(150, 0, 100)  # 100

# Вызов через экземпляр тоже работает (но экземпляр не используется):
_utils = MathUtils()
_also_clamped = _utils.clamp(-5, 0, 100)  # 0

# ============================================================
# 2) Статический метод vs метод экземпляра
# ============================================================
# Метод экземпляра нужен, когда используются self.name, self.balance и т.д.
# Статический — когда достаточно переданных аргументов.


class Temperature:
    """Хранит значение в Цельсиях; конвертация — статическая."""

    def __init__(self, celsius: float):
        self.celsius = celsius

    def __str__(self) -> str:
        return f"{self.celsius:.1f} °C"

    @staticmethod
    def celsius_to_fahrenheit(c: float) -> float:
        return c * 9 / 5 + 32

    @staticmethod
    def fahrenheit_to_celsius(f: float) -> float:
        return (f - 32) * 5 / 9

    def to_fahrenheit(self) -> float:
        # Метод экземпляра может вызывать статический
        return Temperature.celsius_to_fahrenheit(self.celsius)


t = Temperature(25)
_f = t.to_fahrenheit()  # 77.0

# ============================================================
# 3) Валидация и фабрики — типичные случаи
# ============================================================


class User:
    def __init__(self, username: str, email: str):
        if not User.is_valid_username(username):
            raise ValueError("Некорректное имя пользователя")
        if not User.is_valid_email(email):
            raise ValueError("Некорректный email")
        self.username = username
        self.email = email

    @staticmethod
    def is_valid_username(name: str) -> bool:
        return 3 <= len(name) <= 20 and name.isalnum()

    @staticmethod
    def is_valid_email(email: str) -> bool:
        return "@" in email and "." in email.split("@")[-1]

    def __str__(self) -> str:
        return f"User({self.username}, {self.email})"


# Проверки можно вызывать до создания объекта:
# User.is_valid_email("test@mail.com")  -> True

# ============================================================
# 4) Статический vs @classmethod (кратко)
# ============================================================
# @classmethod получает cls — класс, через который вызвали метод.
# Удобен для альтернативных конструкторов: Date.from_iso("2024-01-01").
#
# @staticmethod не получает cls. Не создаёт объект и не читает класс.
#
# Если методу нужен только cls для вызова User(...) — это classmethod.
# Если cls не нужен — staticmethod или обычная функция в модуле.


class Point:
    def __init__(self, x: float, y: float):
        self.x = x
        self.y = y

    @classmethod
    def origin(cls) -> "Point":
        """Альтернативный конструктор — нужен cls."""
        return cls(0, 0)

    @staticmethod
    def distance(x1: float, y1: float, x2: float, y2: float) -> float:
        """Расстояние между двумя точками — cls и self не нужны."""
        return ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5

    def __str__(self) -> str:
        return f"Point({self.x}, {self.y})"


_origin = Point.origin()
_dist = Point.distance(0, 0, 3, 4)  # 5.0

# ============================================================
# 5) Можно ли без @staticmethod?
# ============================================================
# Да, но тогда при obj.method() Python передаст self первым аргументом.
# Без декоратора «лишний» self — признак, что нужен @staticmethod.


class BadExample:
    def add(a: int, b: int) -> int:  # без @staticmethod — при вызове BadExample().add(1,2)
        return a + b                 # self попадёт в a, будет ошибка


class GoodExample:
    @staticmethod
    def add(a: int, b: int) -> int:
        return a + b


# GoodExample.add(2, 3)  -> 5

# ============================================================
# 6) Когда НЕ использовать @staticmethod
# ============================================================
# — Метод всё время использует self → обычный метод экземпляра.
# — Нужно создавать объект через cls или читать атрибуты класса → @classmethod.
# — Функция никак не связана с классом → вынесите на уровень модуля.


if __name__ == "__main__":
    print("=== Статические методы (@staticmethod) ===\n")

    print("1) MathUtils.clamp(150, 0, 100):", MathUtils.clamp(150, 0, 100))
    print("   MathUtils.is_even(4):", MathUtils.is_even(4))

    print("\n2) Temperature(25):", t, "-> F:", t.to_fahrenheit())

    print("\n3) User validation:")
    print("   username 'ab':", User.is_valid_username("ab"))
    print("   email ok:", User.is_valid_email("a@b.ru"))
    u = User("ivan123", "ivan@mail.ru")
    print("  ", u)

    print("\n4) Point:")
    print("   origin:", _origin)
    print("   distance (0,0)-(3,4):", _dist)

    print("\n5) GoodExample.add(2, 3):", GoodExample.add(2, 3))

    print("\n--- static_methods_guide.py: конец демо ---")
