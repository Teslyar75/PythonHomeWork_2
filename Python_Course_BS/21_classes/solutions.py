# Решения задач (21_classes) — см. TASKS.md


class Greeter:
    def __init__(self, name: str):
        self.name = name

    def greet(self) -> str:
        return f"Привет, {self.name}!"


class Rectangle:
    def __init__(self, width: float, height: float):
        if width <= 0 or height <= 0:
            raise ValueError("Стороны должны быть положительными")
        self.width = width
        self.height = height

    def area(self) -> float:
        return self.width * self.height

    def perimeter(self) -> float:
        return 2 * (self.width + self.height)

    def __str__(self) -> str:
        return f"Rectangle({self.width}x{self.height})"


class Counter:
    def __init__(self, start: int = 0):
        self.value = start

    def increment(self, step: int = 1) -> None:
        self.value += step

    def reset(self) -> None:
        self.value = 0

    def get_value(self) -> int:
        return self.value


class Book:
    def __init__(self, title: str, author: str):
        self.title = title
        self.author = author

    def __str__(self) -> str:
        return f"{self.title} — {self.author}"


class Circle:
    _PI = 3.141592653589793

    def __init__(self, radius: float):
        if radius <= 0:
            raise ValueError("Радиус должен быть положительным")
        self.radius = radius

    def area(self) -> float:
        return self._PI * self.radius**2


class StringUtils:
    @staticmethod
    def is_palindrome(s: str) -> bool:
        return s == s[::-1]


class Percent:
    def __init__(self, value: float):
        self.value = value

    @staticmethod
    def from_ratio(part: float, whole: float) -> float:
        if whole == 0:
            raise ValueError("whole не может быть 0")
        return (part / whole) * 100

    def __str__(self) -> str:
        return f"{self.value:.1f}%"


class Validator:
    @staticmethod
    def is_positive(n: float) -> bool:
        return n > 0

    @staticmethod
    def is_non_empty(s: str) -> bool:
        return len(s) > 0


class Product:
    def __init__(self, name: str, price: float):
        if not Validator.is_non_empty(name):
            raise ValueError("Имя не может быть пустым")
        if not Validator.is_positive(price):
            raise ValueError("Цена должна быть положительной")
        self.name = name
        self.price = price


class Geometry:
    _PI = 3.141592653589793

    @staticmethod
    def rectangle_area(width: float, height: float) -> float:
        if width <= 0 or height <= 0:
            raise ValueError("Стороны должны быть положительными")
        return width * height

    @staticmethod
    def circle_area(radius: float) -> float:
        if radius <= 0:
            raise ValueError("Радиус должен быть положительным")
        return Geometry._PI * radius**2


if __name__ == "__main__":
    assert Greeter("Анна").greet() == "Привет, Анна!"

    r = Rectangle(3, 4)
    assert r.area() == 12
    assert r.perimeter() == 14
    assert str(r) == "Rectangle(3x4)"

    c = Counter(10)
    c.increment()
    c.increment(5)
    assert c.get_value() == 16
    c.reset()
    assert c.get_value() == 0

    b = Book("1984", "Оруэлл")
    assert str(b) == "1984 — Оруэлл"

    circle = Circle(2)
    assert abs(circle.area() - 12.566370614359172) < 1e-9

    assert StringUtils.is_palindrome("топот") is True
    assert StringUtils.is_palindrome("python") is False

    assert abs(Percent.from_ratio(25, 100) - 25.0) < 1e-9
    assert str(Percent(33.333)) == "33.3%"

    assert Validator.is_positive(1) is True
    assert Validator.is_positive(0) is False
    p = Product("Хлеб", 40.0)
    assert p.name == "Хлеб"

    assert Geometry.rectangle_area(3, 4) == 12
    assert abs(Geometry.circle_area(2) - 12.566370614359172) < 1e-9

    print("21_classes: ок")
