# Наследование классов в Python
# ==============================
# Полный учебный конспект с примерами.
# Запуск: python inheritance_guide.py
#
# Наследование — механизм ООП: один класс (потомок, subclass)
# получает атрибуты и методы другого класса (родителя, base class)
# и может их расширять или переопределять.
#
# Синтаксис:
#   class Child(Parent):
#       ...

# ============================================================
# 1) Базовый пример
# ============================================================
#
# class Animal — родитель (базовый класс, суперкласс)
# class Dog(Animal) — потомок (подкласс, производный класс)
#
# Dog «является» Animal (отношение is-a): собака — это животное.


class Animal:
    def __init__(self, name: str):
        self.name = name

    def speak(self) -> str:
        return "..."

    def __str__(self) -> str:
        return f"{self.__class__.__name__}({self.name})"


class Dog(Animal):
    def speak(self) -> str:
        return f"{self.name}: гав!"


class Cat(Animal):
    def speak(self) -> str:
        return f"{self.name}: мяу!"


_dog = Dog("Рекс")
# _dog.name унаследован через Animal.__init__
# _dog.speak() — переопределённый метод Dog

# ============================================================
# 2) super() — вызов родительской реализации
# ============================================================
#
# super() возвращает прокси родительского класса по MRO.
# Частый случай: super().__init__(...) в __init__ потомка.
#
# В Python 3: super() без аргументов (внутри метода экземпляра).
# Явно: super(Dog, self).__init__(name) — старый стиль, реже нужен.


class Employee:
    def __init__(self, name: str, employee_id: int):
        self.name = name
        self.employee_id = employee_id

    def info(self) -> str:
        return f"{self.name} (#{self.employee_id})"


class Manager(Employee):
    def __init__(self, name: str, employee_id: int, department: str):
        super().__init__(name, employee_id)  # инициализация Employee
        self.department = department

    def info(self) -> str:
        base = super().info()  # вызов Employee.info(self)
        return f"{base}, отдел: {self.department}"


_mgr = Manager("Анна", 101, "IT")

# ============================================================
# 3) Переопределение (override) и расширение
# ============================================================
#
# override — полностью заменить метод родителя (Dog.speak).
# extend   — вызвать super().method() и добавить своё (Manager.info).


class Logger:
    def log(self, message: str) -> None:
        print(f"[LOG] {message}")


class TimestampLogger(Logger):
    def log(self, message: str) -> None:
        from datetime import datetime

        stamp = datetime.now().strftime("%H:%M:%S")
        super().log(f"{stamp} {message}")  # расширение, не замена логики


# ============================================================
# 4) isinstance и issubclass
# ============================================================
#
# isinstance(obj, Class)  — obj является экземпляром Class (или потомка)
# issubclass(A, B)      — A наследует B (или A is B)


# isinstance(_dog, Dog)      -> True
# isinstance(_dog, Animal)   -> True  — потомок считается «животным»
# issubclass(Dog, Animal)    -> True
# issubclass(Dog, Cat)       -> False

# ============================================================
# 5) Наследование атрибутов класса
# ============================================================
#
# Атрибуты класса родителя видны потомку.
# Присвоение SubClass.attr создаёт атрибут в потомке, Base.attr не меняется.


class Vehicle:
    wheels = 4


class Motorcycle(Vehicle):
    wheels = 2  # переопределение атрибута класса


# Motorcycle.wheels == 2, Vehicle.wheels == 4

# ============================================================
# 6) Цепочка наследования (несколько уровней)
# ============================================================


class Shape:
    def __init__(self, color: str):
        self.color = color

    def describe(self) -> str:
        return f"фигура, цвет {self.color}"


class Rectangle(Shape):
    def __init__(self, color: str, width: float, height: float):
        super().__init__(color)
        self.width = width
        self.height = height

    def area(self) -> float:
        return self.width * self.height

    def describe(self) -> str:
        return f"прямоугольник {self.width}x{self.height}, {super().describe()}"


class Square(Rectangle):
    def __init__(self, color: str, side: float):
        super().__init__(color, side, side)


_sq = Square("red", 5)
# _sq.area() == 25

# ============================================================
# 7) MRO — порядок поиска методов (Method Resolution Order)
# ============================================================
#
# При obj.method() Python ищет method в классе obj и дальше по цепочке
# базовых классов. Порядок — MRO.
#
# Class.__mro__  или  Class.mro()  — кортеж классов.
# Алгоритм C3 (упрощённо): слева направо базы, без дубликатов, родители
# после потомков.


class A:
    def hello(self) -> str:
        return "A"


class B(A):
    def hello(self) -> str:
        return "B"


class C(A):
    def hello(self) -> str:
        return "C"


class D(B, C):
    pass


# D.__mro__  -> (D, B, C, A, object)
# D().hello() -> "B"  — первый в MRO с методом hello

# ============================================================
# 8) Множественное наследование (кратко)
# ============================================================
#
# class D(B, C):  — несколько родителей.
# Осторожно: «ромб» и конфликты имён. Изучайте MRO: print(D.mro()).
# super() в множественном наследовании идёт по MRO, не «только в B».
#
# Предпочитайте композицию («has-a»), если нет явной иерархия is-a.


class Flyer:
    def fly(self) -> str:
        return "летаю"


class Swimmer:
    def swim(self) -> str:
        return "плаваю"


class Duck(Animal, Flyer, Swimmer):
    def __init__(self, name: str):
        super().__init__(name)

    def speak(self) -> str:
        return f"{self.name}: кря!"


_duck = Duck("Дональд")

# ============================================================
# 9) Наследование vs композиция
# ============================================================
#
# is-a  (наследование):  Dog is Animal     — собака ЯВЛЯЕТСЯ животным
# has-a (композиция):    Car has Engine    — машина ИМЕЕТ двигатель
#
# Не наследуйте только ради переиспользования кода — часто лучше
# передать объект в __init__: self.engine = Engine().


class Engine:
    def start(self) -> str:
        return "двигатель заведён"


class Car:
    def __init__(self, model: str):
        self.model = model
        self.engine = Engine()  # композиция

    def start(self) -> str:
        return f"{self.model}: {self.engine.start()}"


# ============================================================
# 10) object — базовый класс всех классов
# ============================================================
#
# class Foo:  эквивалентно  class Foo(object):
# Все классы наследуют object, если родитель не указан.


class Plain:
    pass


# issubclass(Plain, object) -> True

# ============================================================
# 11) Абстрактные классы (кратко)
# ============================================================
#
# from abc import ABC, abstractmethod
#
# class Shape(ABC):
#     @abstractmethod
#     def area(self) -> float: ...
#
# Shape() — TypeError; наследник обязан реализовать area.


# ============================================================
# 12) Шпаргалка
# ============================================================
#
#   class Child(Parent):           наследование
#   super().__init__(...)          вызов родителя
#   def method(self): ...          переопределение
#   super().method()               расширение родителя
#   isinstance(x, Parent)            проверка типа
#   issubclass(Child, Parent)        проверка иерархии
#   Child.__mro__                    порядок поиска методов
#
# Связанные файлы: classes_guide.py, class_attributes_guide.py,
#                  magic_methods_guide.py


if __name__ == "__main__":
    print("=== Наследование классов ===\n")

    print("1) Animal -> Dog/Cat:")
    for pet in (Dog("Рекс"), Cat("Мурка")):
        print(f"   {pet} -> {pet.speak()}")

    print("\n2) Manager + super():", _mgr.info())

    print("\n3) isinstance / issubclass:")
    print("   isinstance(Dog('x'), Animal):", isinstance(Dog("x"), Animal))
    print("   issubclass(Dog, Animal):", issubclass(Dog, Animal))

    print("\n4) Vehicle.wheels:", Vehicle.wheels, "| Motorcycle:", Motorcycle.wheels)

    print("\n5) Square area:", _sq.area(), "|", _sq.describe())

    print("\n6) MRO класса D:", [c.__name__ for c in D.__mro__])
    print("   D().hello():", D().hello())

    print("\n7) Duck (множественное):", _duck.speak(), _duck.fly(), _duck.swim())

    print("\n8) Car (композиция):", Car("Sedan").start())

    print("\n--- inheritance_guide.py: конец демо ---")
