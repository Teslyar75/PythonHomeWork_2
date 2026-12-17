# Решения задач (22_class_methods) — см. TASKS.md


class Point:
    def __init__(self, x: float, y: float):
        self.x = x
        self.y = y

    @classmethod
    def origin(cls) -> "Point":
        return cls(0, 0)

    @classmethod
    def from_tuple(cls, pair: tuple[float, float]) -> "Point":
        x, y = pair
        return cls(x, y)


class Date:
    def __init__(self, year: int, month: int, day: int):
        self.year = year
        self.month = month
        self.day = day

    @classmethod
    def from_iso(cls, text: str) -> "Date":
        parts = text.split("-")
        if len(parts) != 3:
            raise ValueError("Ожидается YYYY-MM-DD")
        year, month, day = (int(p) for p in parts)
        return cls(year, month, day)


class Temperature:
    def __init__(self, celsius: float):
        self.celsius = celsius

    @classmethod
    def from_fahrenheit(cls, f: float) -> "Temperature":
        return cls((f - 32) * 5 / 9)


class Rectangle:
    def __init__(self, width: float, height: float):
        if width <= 0 or height <= 0:
            raise ValueError("Стороны должны быть положительными")
        self.width = width
        self.height = height

    @classmethod
    def square(cls, side: float) -> "Rectangle":
        if side <= 0:
            raise ValueError("Сторона должна быть положительной")
        return cls(side, side)


class Product:
    def __init__(self, name: str, price: float):
        self.name = name
        self.price = price

    @classmethod
    def from_dict(cls, data: dict) -> "Product":
        return cls(name=data["name"], price=data["price"])

    @classmethod
    def from_discount(cls, name: str, price: float, percent: float) -> "Product":
        if not 0 <= percent <= 100:
            raise ValueError("percent должен быть от 0 до 100")
        discounted = price * (1 - percent / 100)
        return cls(name, discounted)


if __name__ == "__main__":
    assert Point.origin().x == 0 and Point.from_tuple((3, 4)).y == 4

    d = Date.from_iso("2024-05-26")
    assert (d.year, d.month, d.day) == (2024, 5, 26)

    t = Temperature.from_fahrenheit(32)
    assert abs(t.celsius) < 1e-9

    sq = Rectangle.square(5)
    assert sq.width == sq.height == 5

    p = Product.from_dict({"name": "Хлеб", "price": 40})
    assert p.name == "Хлеб" and p.price == 40

    p2 = Product.from_discount("Молоко", 100, 20)
    assert abs(p2.price - 80) < 1e-9

    print("22_class_methods: ок")
