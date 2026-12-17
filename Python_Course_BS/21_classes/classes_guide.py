# Классы и объекты в Python — урок 1
# ===================================
# Теория: CLASSES.md
# Запуск: python classes_guide.py
#
# В этом файле:
#   — что такое класс и экземпляр;
#   — __init__, self, атрибуты экземпляра;
#   — методы экземпляра;
#   — __str__;
#   — несколько объектов одного класса.

# ============================================================
# 1) Класс — описание, объект — экземпляр
# ============================================================
# class ИмяКласса:  — объявление типа «сущности».
# Переменная после вызова ИмяКласса(...) — конкретный объект в памяти.


class Dog:
    """Пример класса: собака с кличкой."""

    # --- Конструктор / инициализатор ---
    # Вызывается автоматически при Dog("Рекс").
    # self — тот объект, который сейчас создаётся.

    def __init__(self, name: str, age: int = 1):
        self.name = name      # атрибут экземпляра
        self.age = age

    # --- Метод экземпляра ---
    # Первый параметр всегда self — доступ к полям объекта.

    def bark(self) -> str:
        return f"{self.name}: гав!"

    # --- Строковое представление для print() ---
    def __str__(self) -> str:
        return f"Dog(name={self.name!r}, age={self.age})"


# Создание объектов (экземпляров) — вызов класса как функции
rex = Dog("Рекс", 3)
buddy = Dog("Бадди")  # age по умолчанию = 1

# Атрибуты — данные объекта
print(rex.name, rex.age)

# Методы — действия объекта
print(rex.bark())

# print использует __str__
print(rex)
print(buddy)

# type показывает класс
print(type(rex))       # <class '__main__.Dog'>
print(isinstance(rex, Dog))  # True

# ============================================================
# 2) Атрибуты можно менять после создания
# ============================================================


class Counter:
    """Счётчик с методом increment."""

    def __init__(self, start: int = 0):
        self.value = start

    def increment(self, step: int = 1) -> None:
        self.value += step

    def reset(self) -> None:
        self.value = 0

    def __str__(self) -> str:
        return f"Counter({self.value})"


counter = Counter(10)
counter.increment()
counter.increment(5)
# counter.value == 16

# ============================================================
# 3) Метод vs обычная функция
# ============================================================
# Метод «привязан» к объекту: внутри есть доступ к self.
# Функция снаружи класса не знает про поля объекта, пока вы не передадите их явно.
#
#   def bark_standalone(dog_name): ...
#   rex.bark()  — удобнее: данные уже в self.name


class Rectangle:
    """Прямоугольник: ширина, высота, площадь."""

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


rect = Rectangle(3, 4)
# rect.area() == 12

# ============================================================
# 4) Несколько объектов — независимое состояние
# ============================================================
# У каждого экземпляра свои атрибуты. Изменение rex.age не трогает buddy.age.


class BankAccount:
    """Простой счёт: владелец и баланс."""

    def __init__(self, owner: str, balance: float = 0.0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Сумма пополнения должна быть > 0")
        self.balance += amount

    def withdraw(self, amount: float) -> bool:
        if amount <= 0 or amount > self.balance:
            return False
        self.balance -= amount
        return True

    def __str__(self) -> str:
        return f"BankAccount({self.owner}, balance={self.balance:.2f})"


account_alice = BankAccount("Алиса", 1000)
account_bob = BankAccount("Боб")
account_alice.deposit(500)
account_bob.withdraw(50)  # False — баланс 0

# ============================================================
# 5) Класс без своего __init__
# ============================================================
# Если __init__ не определён, используется пустой от базового object.
# Атрибуты можно добавить и позже (в учебных примерах так делают редко).


class EmptyShell:
    pass


shell = EmptyShell()
shell.message = "атрибут добавили после создания"
# Лучше явно описывать поля в __init__ — так код понятнее.

# ============================================================
# 6) Соглашения именования
# ============================================================
# Имя класса — CapWords (CamelCase): BankAccount, Dog.
# Методы и атрибуты — snake_case: deposit, self.balance.
# «Приватные» поля позже: одно подчёркивание _balance, два __name (name mangling).


if __name__ == "__main__":
    print("=== Урок 1: классы и объекты ===\n")

    print("1) Dog:")
    print(" ", rex)
    print(" ", rex.bark())
    print(" ", buddy.bark())

    print("\n2) Counter:")
    c = Counter(0)
    c.increment()
    c.increment(2)
    print(" ", c)

    print("\n3) Rectangle 3x4:")
    r = Rectangle(3, 4)
    print(" ", r, "area =", r.area(), "perimeter =", r.perimeter())

    print("\n4) BankAccount:")
    a = BankAccount("Алиса", 100)
    a.deposit(50)
    print(" ", a, "withdraw 200:", a.withdraw(200))
    print(" ", a, "withdraw 30:", a.withdraw(30))
    print(" ", a)

    print("\n5) type / isinstance:")
    print(" ", type(rex), isinstance(rex, Dog))

    print("\n--- classes_guide.py: конец демо ---")
