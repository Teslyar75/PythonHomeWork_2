# Атрибуты классов и экземпляров в Python
# ========================================
# Полный конспект по атрибутам в ООП Python.
# Запуск: python class_attributes_guide.py
#
# Содержание:
#   1) Атрибут экземпляра vs атрибут класса
#   2) Где хранятся (__dict__)
#   3) Поиск атрибута (MRO на уровне instance/class)
#   4) Изменение: obj.x vs Class.x
#   5) Изменяемые атрибуты класса (ловушка со списками)
#   6) Константы и настройки на уровне класса
#   7) Наследование атрибутов класса
#   8) Соглашения: _one, __two (name mangling)
#   9) @property, __slots__, dataclass (кратко)
#  10) classmethod и атрибуты класса
#  11) hasattr, getattr, setattr, delattr
#  12) __annotations__

# ============================================================
# 1) Два вида данных в классе
# ============================================================
#
#   АТРИБУТ ЭКЗЕМПЛЯРА (instance attribute)
#     — свой у каждого объекта;
#     — обычно создаётся в __init__: self.name = name;
#     — хранится в obj.__dict__ (если нет __slots__).
#
#   АТРИБУТ КЛАССА (class attribute)
#     — один на класс, общий для всех экземпляров (пока объект
#       не создаст одноимённый атрибут у себя);
#     — задаётся в теле class, на уровне методов: species = "Canis";
#     — хранится в ClassName.__dict__.
#
#   |                    | Экземпляр (self.x)     | Класс (Class.x)        |
#   |--------------------|------------------------|------------------------|
#   | Где объявляют      | self.x = ... в __init__| x = ... в теле class   |
#   | У каждого объекта  | своё значение          | одно на класс*         |
#   | Типичное use       | имя, баланс, возраст   | константа, счётчик, default |
#
#   * Если obj.x = ... и x не было у obj — создаётся атрибут экземпляра,
#     атрибут класса при этом не затирается.


class Dog:
    species = "Canis familiaris"  # атрибут КЛАССА — общий «шаблон»

    def __init__(self, name: str, age: int):
        self.name = name          # атрибут ЭКЗЕМПЛЯРА
        self.age = age


rex = Dog("Рекс", 3)
buddy = Dog("Бадди", 5)

# Чтение атрибута класса через объект — ищется и там, и в классе:
_rex_species = rex.species   # "Canis familiaris" — взято из Dog.species

# ============================================================
# 2) Где лежат атрибуты: __dict__
# ============================================================
# У экземпляра: instance.__dict__ — только атрибуты ЭТОГО объекта.
# У класса:     Class.__dict__  — атрибуты класса + методы + метаданные.


class Account:
    bank_name = "PythonBank"  # класс

    def __init__(self, owner: str):
        self.owner = owner      # экземпляр
        self.balance = 0.0


acc = Account("Алиса")
# acc.__dict__           -> {'owner': 'Алиса', 'balance': 0.0}
# Account.__dict__['bank_name'] -> 'PythonBank'
# 'bank_name' не в acc.__dict__, но acc.bank_name работает через класс

# ============================================================
# 3) Порядок поиска атрибута
# ============================================================
# obj.attr:
#   1) есть ли attr в obj.__dict__ (или в слотах)?
#   2) если нет — ищем в классе obj.__class__ и его предках (MRO)
#   3) если найден descriptor (property, classmethod) — вызывается он
#   4) иначе AttributeError
#
# Class.attr — только в цепочке классов, без obj.__dict__.


class DemoLookup:
    shared = "from class"

    def __init__(self):
        self.shared = "from instance"


d = DemoLookup()
# d.shared == "from instance"  — свой атрибут экземпляра перекрывает классовый
# DemoLookup.shared == "from class"  — у класса значение не менялось

# ============================================================
# 4) Запись: obj.x = ... vs Class.x = ...
# ============================================================
# obj.x = value  — почти всегда создаёт/меняет атрибут ЭКЗЕМПЛЯРА.
# Class.x = value — меняет атрибут КЛАССА; все объекты без своего x увидят новое.
#
# Исключение: если x — descriptor на классе (property с setter только на class).


class CounterDemo:
    value = 0  # атрибут класса

    def __init__(self):
        pass


a = CounterDemo()
b = CounterDemo()

# ОПАСНО: присвоение через экземпляр создаёт СВОЙ value у a:
a.value = 10
# a.value == 10, b.value == 0, CounterDemo.value == 0

CounterDemo.value = 99
# b.value == 99 (нет своего value), a.value == 10 (есть свой)

# ============================================================
# 5) ЛОВУШКА: изменяемый атрибут класса (list, dict, set)
# ============================================================
# НИКОГДА не делайте так для данных, уникальных у каждого объекта:
#
#   class Bad:
#       items = []          # один список на ВСЕ экземпляры!
#       def add(self, x):
#           self.items.append(x)
#
# append меняет общий список. Правильно:


class Good:
    def __init__(self):
        self.items: list = []  # свой список у каждого объекта

    def add(self, item):
        self.items.append(item)


class BadShared:
    items: list = []  # один list на весь класс — ошибка для данных экземпляра


# x = BadShared(); x.items.append(1) — изменит list для всех объектов класса

# Для неизменяемых значений (int, str, tuple) атрибут класса безопаснее.

# ============================================================
# 6) Константы и настройки на уровне класса
# ============================================================
# Имена ЗАГЛАВНЫМИ или с ведущим _ — соглашение «не менять снаружи».
# Python не запрещает изменение, это договорённость между программистами.


class Circle:
    PI = 3.141592653589793
    DEFAULT_RADIUS = 1.0

    def __init__(self, radius: float = DEFAULT_RADIUS):
        self.radius = radius

    def area(self) -> float:
        return Circle.PI * self.radius**2


# ============================================================
# 7) Счётчик экземпляров — типичный атрибут класса
# ============================================================


class Widget:
    _instances_created: int = 0

    def __init__(self, label: str):
        self.label = label
        Widget._instances_created += 1

    @classmethod
    def instances_created(cls) -> int:
        return cls._instances_created


# ============================================================
# 8) Наследование атрибутов класса
# ============================================================
# Подкласс видит атрибуты родителя. Присвоение SubClass.x создаёт
# атрибут в SubClass, не трогая Base.x (если только не ищем через Base).


class Animal:
    kingdom = "Animalia"
    legs = 4


class Snake(Animal):
    legs = 0  # переопределение атрибута класса в потомке


_snake = Snake()
# Snake.legs == 0, Animal.legs == 4
# _snake.legs == 0 — из Snake

# ============================================================
# 9) «Приватность»: _protected и __mangled
# ============================================================
# Один _  — «внутренний, не трогай снаружи» (соглашение).
# Два __  — name mangling: __balance -> _ClassName__balance
#           затрудняет случайный доступ снаружи, не настоящая private.


class Wallet:
    def __init__(self, balance: float):
        self.__balance = balance  # _Wallet__balance

    def deposit(self, amount: float) -> None:
        self.__balance += amount

    def get_balance(self) -> float:
        return self.__balance


# wallet.__balance — AttributeError
# wallet._Wallet__balance — технически доступно (не используйте так)

# ============================================================
# 10) @property — атрибут «как поле», логика в методах
# ============================================================


class Temperature:
    def __init__(self, celsius: float):
        self._celsius = celsius

    @property
    def celsius(self) -> float:
        return self._celsius

    @celsius.setter
    def celsius(self, value: float) -> None:
        if value < -273.15:
            raise ValueError("Ниже абсолютного нуля")
        self._celsius = value

    @property
    def fahrenheit(self) -> float:
        return self._celsius * 9 / 5 + 32


# t.celsius = 25  — вызывает setter, не просто запись в __dict__

# ============================================================
# 11) __slots__ — фиксированный набор атрибутов экземпляра
# ============================================================
# Экономия памяти; нельзя добавить произвольный obj.new_attr (если не в slots).


class Point2D:
    __slots__ = ("x", "y")

    def __init__(self, x: float, y: float):
        self.x = x
        self.y = y


# Point2D.__dict__ у экземпляра нет (обычно) — только x, y в слотах

# ============================================================
# 12) Аннотации типов на уровне класса
# ============================================================
# class Foo:
#     count: int = 0      — атрибут класса с аннотацией
#     name: str           — только аннотация (без значения), не атрибут до присвоения


class TypedConfig:
    env: str = "dev"
    timeout: float = 30.0
    # debug: bool  — только hint, debug не существует пока не присвоите


# TypedConfig.__annotations__

# ============================================================
# 13) dataclass — автогенерация атрибутов экземпляра
# ============================================================
# from dataclasses import dataclass, field
#
# @dataclass
# class User:
#     name: str
#     tags: list = field(default_factory=list)  # свой list у каждого!
#
# Поля без default_factory=list — иначе снова общий mutable.


# ============================================================
# 14) Динамический доступ: hasattr, getattr, setattr, delattr
# ============================================================


class Dynamic:
    def __init__(self):
        self.a = 1


_dyn = Dynamic()
_has = hasattr(_dyn, "a")
_val = getattr(_dyn, "a", None)
setattr(_dyn, "b", 2)
# delattr(_dyn, "b")

# ============================================================
# 15) classmethod и изменение атрибутов класса
# ============================================================


class AppSettings:
    debug: bool = False

    @classmethod
    def enable_debug(cls) -> None:
        cls.debug = True

    @classmethod
    def is_debug(cls) -> bool:
        return cls.debug


# ============================================================
# 16) Краткая шпаргалка
# ============================================================
#
#   self.x = 1           → атрибут экземпляра
#   Class.x = 1          → атрибут класса
#   x = 1 в теле class   → атрибут класса
#   mutable default      → только в __init__ (self.items = [])
#   константа            → PI = 3.14 на классе
#   «скрыть»             → _internal, __mangled
#   вычисляемое поле     → @property
#   ограничить поля      → __slots__
#
# Связанные файлы: classes_guide.py, static_methods_guide.py,
#                  ../22_class_methods/class_methods_guide.py


if __name__ == "__main__":
    print("=== Атрибуты классов и экземпляров ===\n")

    print("1) Dog:")
    print("   rex:", rex.name, rex.age, rex.species)
    print("   buddy:", buddy.name, buddy.species)

    print("\n2) __dict__ Account:")
    print("   acc.__dict__:", acc.__dict__)
    print("   Account.bank_name:", Account.bank_name)

    print("\n3) DemoLookup d.shared:", DemoLookup().shared)

    a_cd, b_cd = CounterDemo(), CounterDemo()
    a_cd.value = 10
    CounterDemo.value = 99
    print("\n4) CounterDemo после a.value=10, Class.value=99:")
    print("   a.value:", a_cd.value, "b.value:", b_cd.value)

    x_bs, y_bs = BadShared(), BadShared()
    x_bs.items.append(99)
    print("\n5) BadShared ловушка — y.items:", y_bs.items)

    g1, g2 = Good(), Good()
    g1.add("a")
    print("   Good — g2.items:", g2.items, "(пустой, свой список)")

    w = Widget("A")
    Widget("B")
    print("\n6) Widget instances:", Widget.instances_created())

    print("\n7) Snake.legs:", Snake.legs, "Animal.legs:", Animal.legs)

    wallet = Wallet(100)
    wallet.deposit(50)
    print("\n8) Wallet balance:", wallet.get_balance())

    t = Temperature(0)
    t.celsius = 100
    print("\n9) Temperature 100C -> F:", t.fahrenheit)

    p = Point2D(1, 2)
    print("\n10) Point2D slots:", p.x, p.y)

    AppSettings.enable_debug()
    print("\n11) AppSettings.debug:", AppSettings.is_debug())

    print("\n--- class_attributes_guide.py: конец демо ---")
