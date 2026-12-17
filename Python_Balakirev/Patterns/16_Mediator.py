"""
ПАТТЕРН: ПОСРЕДНИК (Mediator)

Назначение:
    Определяет объект, инкапсулирующий способ взаимодействия множества объектов.
    Посредник устраняет прямые связи между объектами, заставляя их взаимодействовать
    через себя, что делает систему слабо связанной.

Когда использовать:
    - Когда множество объектов взаимодействуют сложным образом, и зависимости между
      ними запутаны и трудны для понимания
    - Когда нельзя повторно использовать объект, потому что он слишком сильно связан
      с другими объектами
    - Когда поведение, распределенное между несколькими классами, должно быть
      настраиваемым без создания множества подклассов
    - Когда нужно централизовать сложную логику взаимодействия между компонентами

Преимущества:
    + Устраняет зависимости между компонентами
    + Упрощает взаимодействие между объектами
    + Централизует управление взаимодействием
    + Упрощает повторное использование компонентов
    + Упрощает изменение взаимодействия между компонентами

Недостатки:
    - Посредник может стать "божественным объектом" (God Object)
    - Может усложнить код из-за централизации логики
    - Может снизить производительность из-за дополнительного уровня абстракции

Примеры использования:
    - GUI: диалоговые окна, где компоненты взаимодействуют через посредника
    - Чат-системы: сервер как посредник между пользователями
    - Игры: игровой движок как посредник между игровыми объектами
    - Веб-фреймворки: контроллер как посредник между моделью и представлением
    - Торговые системы: биржа как посредник между покупателями и продавцами

Отличие от других паттернов:
    - Mediator: централизует коммуникацию между компонентами
    - Facade: упрощает интерфейс подсистемы
    - Observer: уведомляет о изменениях без прямой связи
"""

from __future__ import annotations
from abc import ABC


class Mediator(ABC):
    """
    Интерфейс Посредника предоставляет метод, используемый компонентами для
    уведомления посредника о различных событиях. Посредник может реагировать на
    эти события и передавать исполнение другим компонентам.
    """

    def notify(self, sender: object, event: str) -> None:
        pass


class ConcreteMediator(Mediator):
    def __init__(self, component1: Component1, component2: Component2) -> None:
        self._component1 = component1
        self._component1.mediator = self
        self._component2 = component2
        self._component2.mediator = self

    def notify(self, sender: object, event: str) -> None:
        if event == "A":
            print("Mediator reacts on A and triggers following operations:")
            self._component2.do_c()
        elif event == "D":
            print("Mediator reacts on D and triggers following operations:")
            self._component1.do_b()
            self._component2.do_c()


class BaseComponent:
    """
    Базовый Компонент обеспечивает базовую функциональность хранения экземпляра
    посредника внутри объектов компонентов.
    """

    def __init__(self, mediator: Mediator = None) -> None:
        self._mediator = mediator

    @property
    def mediator(self) -> Mediator:
        return self._mediator

    @mediator.setter
    def mediator(self, mediator: Mediator) -> None:
        self._mediator = mediator


"""
Конкретные Компоненты реализуют различную функциональность. Они не зависят от
других компонентов. Они также не зависят от каких-либо конкретных классов
посредников.
"""


class Component1(BaseComponent):
    def do_a(self) -> None:
        print("Component 1 does A.")
        self.mediator.notify(self, "A")

    def do_b(self) -> None:
        print("Component 1 does B.")


class Component2(BaseComponent):
    def do_c(self) -> None:
        print("Component 2 does C.")

    def do_d(self) -> None:
        print("Component 2 does D.")
        self.mediator.notify(self, "D")


if __name__ == "__main__":
    # Клиентский код.
    c1 = Component1()
    c2 = Component2()
    mediator = ConcreteMediator(c1, c2)

    print("Client triggers operation A.")
    c1.do_a()

    print("\n", end="")

    print("Client triggers operation D.")
    c2.do_d()
