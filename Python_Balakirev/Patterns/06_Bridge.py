"""
ПАТТЕРН: МОСТ (Bridge)

Назначение:
    Разделяет абстракцию и реализацию так, чтобы они могли изменяться независимо.
    Использует инкапсуляцию, агрегацию и наследование для разделения ответственности.

Когда использовать:
    - Когда нужно разделить абстракцию и реализацию, чтобы они могли изменяться
      независимо
    - Когда изменения в реализации не должны влиять на клиентов
    - Когда нужно скрыть детали реализации от клиента
    - Когда есть необходимость переключаться между реализациями во время выполнения
    - Когда нужно избежать постоянной привязки между абстракцией и реализацией

Преимущества:
    + Разделяет абстракцию и реализацию
    + Улучшает расширяемость (можно расширять абстракцию и реализацию независимо)
    + Скрывает детали реализации от клиента
    + Позволяет изменять реализацию во время выполнения

Недостатки:
    - Увеличивает сложность кода из-за дополнительных классов
    - Может быть избыточным для простых случаев

Примеры использования:
    - GUI: разделение окон (абстракция) и платформенных API (реализация)
    - Драйверы устройств: разделение интерфейса устройства и его реализации
    - Базы данных: разделение SQL запросов и драйверов БД
    - Форматы файлов: разделение операций с файлами и форматов хранения

Отличие от других паттернов:
    - Adapter: адаптирует несовместимые интерфейсы (после создания)
    - Bridge: разделяет абстракцию и реализацию (на этапе проектирования)
"""

from __future__ import annotations
from abc import ABC, abstractmethod


class Implementation(ABC):
    """
    Реализация определяет интерфейс для всех классов реализации. Он не должен
    соответствовать интерфейсу Абстракции. На практике оба интерфейса могут быть
    совершенно разными. Как правило, интерфейс Реализации предоставляет только
    примитивные операции, в то время как Абстракция определяет операции более
    высокого уровня, основанные на этих примитивах.
    """

    @abstractmethod
    def operation_implementation(self) -> str:
        pass


class ConcreteImplementationA(Implementation):
    def operation_implementation(self) -> str:
        return "ConcreteImplementationA: Here's the result on the platform A."


class ConcreteImplementationB(Implementation):
    def operation_implementation(self) -> str:
        return "ConcreteImplementationB: Here's the result on the platform B."


class Abstraction:
    """
    Абстракция определяет интерфейс для «управления» частью двух классов
    (один из которых - Реализация).
    """

    def __init__(self, implementation: Implementation) -> None:
        self.implementation = implementation

    def operation(self) -> str:
        return (f"Abstraction: Base operation with:\n"
                f"{self.implementation.operation_implementation()}")


class ExtendedAbstraction(Abstraction):
    """
    Можно расширить Абстракцию без изменения классов Реализации.
    """

    def operation(self) -> str:
        return (f"ExtendedAbstraction: Extended operation with:\n"
                f"{self.implementation.operation_implementation()}")


def client_code(abstraction: Abstraction) -> None:
    """
    За исключением этапа инициализации, когда объект Абстракции связывается с
    определённым объектом Реализации, клиентский код должен зависеть только от
    класса Абстракции. Таким образом, клиентский код может поддерживать любую
    комбинацию абстракции и реализации.
    """

    print(abstraction.operation(), end="")


if __name__ == "__main__":
    """
    Клиентский код должен работать с любой предварительно сконфигурированной
    комбинацией абстракции и реализации.
    """

    implementation = ConcreteImplementationA()
    abstraction = Abstraction(implementation)
    client_code(abstraction)

    print("\n")

    implementation = ConcreteImplementationB()
    abstraction = ExtendedAbstraction(implementation)
    client_code(abstraction)
