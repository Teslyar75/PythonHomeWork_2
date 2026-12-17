"""
ПАТТЕРН: АБСТРАКТНАЯ ФАБРИКА (Abstract Factory)

Назначение:
    Предоставляет интерфейс для создания семейств связанных или зависимых объектов
    без указания их конкретных классов. Гарантирует совместимость создаваемых объектов.

Когда использовать:
    - Когда система должна быть независима от способа создания, компоновки и
      представления продуктов
    - Когда нужно предоставить библиотеку продуктов и показать только их интерфейсы,
      а не реализации
    - Когда нужно обеспечить совместимость продуктов из одного семейства
    - Когда нужно конфигурировать систему одним из множества семейств продуктов

Преимущества:
    + Изолирует конкретные классы от клиента
    + Упрощает замену семейств продуктов
    + Гарантирует совместимость продуктов
    + Соблюдает принцип открытости/закрытости

Недостатки:
    - Сложно добавить новый тип продукта (нужно изменять все фабрики)
    - Увеличивает сложность кода из-за множества классов
    - Требует создания нового класса фабрики для каждого семейства

Примеры использования:
    - GUI библиотеки: создание виджетов для разных ОС (Windows, Mac, Linux)
    - Игры: создание персонажей, оружия, врагов для разных стилей игры
    - Базы данных: создание соединений, запросов для разных СУБД
"""

from __future__ import annotations
from abc import ABC, abstractmethod


class AbstractFactory(ABC):
    """
    Интерфейс Абстрактной Фабрики объявляет набор методов, которые возвращают
    различные абстрактные продукты. Эти продукты называются семейством и связаны
    темой или концепцией высокого уровня. Продукты одного семейства обычно могут
    взаимодействовать между собой. Семейство продуктов может иметь несколько
    вариаций, но продукты одной вариации несовместимы с продуктами другой.
    """

    @abstractmethod
    def create_product_a(self) -> AbstractProductA:
        pass

    @abstractmethod
    def create_product_b(self) -> AbstractProductB:
        pass


class ConcreteFactory1(AbstractFactory):
    """
    Конкретная Фабрика производит семейство продуктов одной вариации. Фабрика
    гарантирует, что выпускаемые продукты совместимы. Обратите внимание, что
    сигнатуры методов Конкретной Фабрики возвращают абстрактный продукт, в то
    время как внутри метода создается экземпляр конкретного продукта.
    """

    def create_product_a(self) -> AbstractProductA:
        return ConcreteProductA1()

    def create_product_b(self) -> AbstractProductB:
        return ConcreteProductB1()


class ConcreteFactory2(AbstractFactory):
    """
    Каждая Конкретная Фабрика имеет соответствующую вариацию продукта.
    """

    def create_product_a(self) -> AbstractProductA:
        return ConcreteProductA2()

    def create_product_b(self) -> AbstractProductB:
        return ConcreteProductB2()


class AbstractProductA(ABC):
    """
    Каждый отдельный продукт семейства продуктов должен иметь базовый интерфейс.
    Все вариации продукта должны реализовывать этот интерфейс.
    """

    @abstractmethod
    def useful_function_a(self) -> str:
        pass


class ConcreteProductA1(AbstractProductA):
    def useful_function_a(self) -> str:
        return "The result of the product A1."


class ConcreteProductA2(AbstractProductA):
    def useful_function_a(self) -> str:
        return "The result of the product A2."


class AbstractProductB(ABC):
    """
    Базовый интерфейс другого продукта. Все продукты могут взаимодействовать друг
    с другом, но правильное взаимодействие возможно только между продуктами одной
    и той же конкретной вариации.
    """

    @abstractmethod
    def useful_function_b(self) -> str:
        """
        Продукт B способен работать самостоятельно...
        """
        pass

    @abstractmethod
    def another_useful_function_b(self, collaborator: AbstractProductA) -> str:
        """
        ...а также взаимодействовать с Продуктами A той же вариации.

        Абстрактная Фабрика гарантирует, что все продукты, которые она создает,
        имеют одинаковую вариацию и, следовательно, совместимы.
        """
        pass


class ConcreteProductB1(AbstractProductB):
    def useful_function_b(self) -> str:
        return "The result of the product B1."

    def another_useful_function_b(self, collaborator: AbstractProductA) -> str:
        result = collaborator.useful_function_a()
        return f"The result of the B1 collaborating with the ({result})"


class ConcreteProductB2(AbstractProductB):
    def useful_function_b(self) -> str:
        return "The result of the product B2."

    def another_useful_function_b(self, collaborator: AbstractProductA) -> str:
        result = collaborator.useful_function_a()
        return f"The result of the B2 collaborating with the ({result})"


def client_code(factory: AbstractFactory) -> None:
    """
    Клиентский код работает с фабриками и продуктами только через абстрактные
    типы: AbstractFactory и AbstractProduct. Это позволяет передавать любой
    подкласс фабрики или продукта клиентскому коду без нарушения его работы.
    """
    product_a = factory.create_product_a()
    product_b = factory.create_product_b()

    print(f"{product_b.useful_function_b()}")
    print(f"{product_b.another_useful_function_b(product_a)}", end="")


if __name__ == "__main__":
    """
    Клиентский код может работать с любым конкретным классом фабрики.
    """
    print("Client: Testing client code with the first factory type:")
    client_code(ConcreteFactory1())

    print("\n")

    print("Client: Testing the same client code with the second factory type:")
    client_code(ConcreteFactory2())
