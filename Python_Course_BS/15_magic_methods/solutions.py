# Решения задач (15_magic_methods) — см. TASKS.md


class Book:
    def __init__(self, title, pages):
        self.title = title
        self.pages = pages

    def __str__(self):
        return f"Книга: {self.title}, стр. {self.pages}"

    def __eq__(self, other):
        if not isinstance(other, Book):
            return NotImplemented
        return self.title == other.title and self.pages == other.pages


class Money:
    def __init__(self, amount: int):
        self.amount = amount

    def __add__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        return Money(self.amount + other.amount)


class Box:
    def __init__(self, value):
        self.value = value

    def __repr__(self):
        return f"Box({self.value!r})"


if __name__ == "__main__":
    b = Book("Python", 300)
    assert "Python" in str(b) and "300" in str(b)
    assert Book("A", 1) == Book("A", 1)
    assert Book("A", 1) != Book("A", 2)
    assert (Money(10) + Money(5)).amount == 15
    assert "Box" in repr(Box(42))
    print("15_magic_methods: ок")
