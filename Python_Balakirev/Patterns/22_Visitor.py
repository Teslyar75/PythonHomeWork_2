"""
ПАТТЕРН: ПОСЕТИТЕЛЬ (Visitor)

Назначение:
    Описывает операцию, выполняемую с элементами структуры объектов. Позволяет
    определить новую операцию без изменения классов элементов, над которыми она
    выполняется. Разделяет алгоритм от структуры объектов, на которой он работает.

Когда использовать:
    - Когда нужно выполнить операцию над всеми элементами сложной структуры объектов
    - Когда структура объектов стабильна, но нужно часто добавлять новые операции
    - Когда нужно избежать "загрязнения" классов операциями, которые для них нехарактерны
    - Когда классы элементов редко изменяются, но часто добавляются новые операции

Преимущества:
    + Упрощает добавление новых операций
    + Группирует связанные операции в одном классе
    + Может накапливать состояние при обходе структуры
    + Соблюдает принцип открытости/закрытости

Недостатки:
    - Сложно добавить новые типы элементов (нужно изменять все посетители)
    - Нарушает инкапсуляцию (посетитель должен знать внутреннюю структуру)
    - Может быть сложно реализовать для структур с циклическими ссылками
    - Увеличивает сложность кода из-за двойной диспетчеризации

Примеры использования:
    - Компиляторы: обход AST (абстрактного синтаксического дерева) для различных операций
    - Документы: различные операции над элементами документа (экспорт, валидация)
    - Файловые системы: различные операции над файлами и папками
    - Графические редакторы: различные операции над графическими элементами
    - Сериализация: преобразование объектов в различные форматы

Компоненты:
    - Visitor: интерфейс для операций над элементами
    - ConcreteVisitor: конкретная реализация операции
    - Element: интерфейс элемента, принимающего посетителя
    - ConcreteElement: конкретный элемент структуры
    - ObjectStructure: структура объектов для обхода

Двойная диспетчеризация:
    Паттерн использует двойную диспетчеризацию - выбор метода зависит от типа
    и посетителя, и элемента. Это позволяет выполнять различные операции над
    различными типами элементов.
"""

from __future__ import annotations
from abc import ABC, abstractmethod
from typing import List


class Component(ABC):
    """
    Интерфейс Компонента объявляет метод accept, который в качестве аргумента
    может получать любой объект, реализующий интерфейс Посетителя.
    """

    @abstractmethod
    def accept(self, visitor: Visitor) -> None:
        pass


class ConcreteComponentA(Component):
    """
    Каждый Конкретный Компонент должен реализовать метод accept таким образом,
    чтобы он вызывал метод посетителя, соответствующий классу компонента.
    """

    def accept(self, visitor: Visitor) -> None:
        """
        Обратите внимание, мы вызываем visitConcreteComponentA, что
        соответствует названию текущего класса. Таким образом мы позволяем
        посетителю узнать, с каким классом компонента он работает.
        """

        visitor.visit_concrete_component_a(self)

    def exclusive_method_of_concrete_component_a(self) -> str:
        """
        Конкретные Компоненты могут иметь особые методы, которые не объявлены в
        их базовом классе или интерфейсе. Посетитель всё же может использовать
        эти методы, поскольку он знает о конкретном классе компонента.
        """

        return "A"


class ConcreteComponentB(Component):
    """
    То же самое здесь: visitConcreteComponentB => ConcreteComponentB
    """

    def accept(self, visitor: Visitor) -> None:
        visitor.visit_concrete_component_b(self)

    def special_method_of_concrete_component_b(self) -> str:
        return "B"


class Visitor(ABC):
    """
    Интерфейс Посетителя объявляет набор методов посещения, соответствующих
    классам Компонентов. Сигнатура метода посещения позволяет посетителю
    определить конкретный класс компонента, с которым он имеет дело.
    """

    @abstractmethod
    def visit_concrete_component_a(self, element: ConcreteComponentA) -> None:
        pass

    @abstractmethod
    def visit_concrete_component_b(self, element: ConcreteComponentB) -> None:
        pass


"""
Конкретные Посетители реализуют несколько версий одного и того же алгоритма,
которые могут работать со всеми классами конкретных компонентов.

Вы можете максимально облегчить понимание паттерна, если будете представлять
Посетителя как человека, который посещает дома. Каждый раз, когда он посещает
дом, он выполняет там какую-то операцию. Например, проверяет электричество,
газ, водопровод и т.д. Таким образом, посетитель может выполнять одну и ту же
операцию во всех домах, но в зависимости от класса дома, операция будет
несколько отличаться.
"""


class ConcreteVisitor1(Visitor):
    def visit_concrete_component_a(self, element) -> None:
        print(f"{element.exclusive_method_of_concrete_component_a()} + ConcreteVisitor1")

    def visit_concrete_component_b(self, element) -> None:
        print(f"{element.special_method_of_concrete_component_b()} + ConcreteVisitor1")


class ConcreteVisitor2(Visitor):
    def visit_concrete_component_a(self, element) -> None:
        print(f"{element.exclusive_method_of_concrete_component_a()} + ConcreteVisitor2")

    def visit_concrete_component_b(self, element) -> None:
        print(f"{element.special_method_of_concrete_component_b()} + ConcreteVisitor2")


def client_code(components: List[Component], visitor: Visitor) -> None:
    """
    Клиентский код может выполнять операции посетителя над любым набором
    элементов, не выясняя их конкретных классов. Операция принятия направляет
    вызов к соответствующей операции в объекте посетителя.
    """

    # ...
    for component in components:
        component.accept(visitor)
    # ...


if __name__ == "__main__":
    components = [ConcreteComponentA(), ConcreteComponentB()]

    print("The client code works with all visitors via the base Visitor interface:")
    visitor1 = ConcreteVisitor1()
    client_code(components, visitor1)

    print("It allows the same client code to work with different types of visitors:")
    visitor2 = ConcreteVisitor2()
    client_code(components, visitor2)
