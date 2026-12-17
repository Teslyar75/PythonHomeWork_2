"""
ПАТТЕРН: СОСТОЯНИЕ (State)

Назначение:
    Позволяет объекту изменять свое поведение в зависимости от внутреннего состояния.
    Создается впечатление, что объект изменил свой класс. Инкапсулирует состояния
    в отдельные классы и делегирует поведение текущему состоянию.

Когда использовать:
    - Когда поведение объекта зависит от его состояния и должно изменяться во время
      выполнения
    - Когда операции имеют большие условные операторы, которые выбирают поведение
      в зависимости от состояния
    - Когда нужно избежать дублирования кода для различных состояний
    - Когда нужно сделать переходы между состояниями явными и управляемыми

Преимущества:
    + Локализует поведение, специфичное для состояния
    + Упрощает переходы между состояниями
    + Устраняет большие условные операторы
    + Упрощает добавление новых состояний
    + Делает код более читаемым и поддерживаемым

Недостатки:
    - Может быть избыточным, если состояний мало и они редко меняются
    - Увеличивает количество классов в системе
    - Может усложнить код из-за необходимости управления переходами

Примеры использования:
    - Автоматы состояний: реализация конечных автоматов
    - Игры: состояния персонажа (идти, бежать, атаковать, защищаться)
    - Документы: состояния документа (черновик, на проверке, опубликован)
    - Процессы: состояния процесса (создан, выполняется, завершен)
    - UI: состояния интерфейса (активен, неактивен, загрузка)

Компоненты:
    - Context: объект, поведение которого зависит от состояния
    - State: абстрактный класс состояния
    - ConcreteState: конкретные реализации состояний
"""

from __future__ import annotations
from abc import ABC, abstractmethod


class Context:
    """
    Контекст определяет интерфейс, представляющий интерес для клиентов. Он также
    хранит ссылку на экземпляр подкласса Состояния, который отображает текущее
    состояние Контекста.
    """

    _state = None
    """
    Ссылка на текущее состояние Контекста.
    """

    def __init__(self, state: State) -> None:
        self.transition_to(state)

    def transition_to(self, state: State):
        """
        Контекст позволяет изменять объект Состояния во время выполнения.
        """

        print(f"Context: Transition to {type(state).__name__}")
        self._state = state
        self._state.context = self

    """
    Контекст делегирует часть своего поведения текущему объекту Состояния.
    """

    def request1(self):
        self._state.handle1()

    def request2(self):
        self._state.handle2()


class State(ABC):
    """
    Базовый класс Состояния объявляет методы, которые должны реализовать все
    Конкретные Состояния, а также предоставляет обратную ссылку на объект
    Контекст, связанный с Состоянием. Эта обратная ссылка может использоваться
    Состояниями для передачи Контекста другому Состоянию.
    """

    @property
    def context(self) -> Context:
        return self._context

    @context.setter
    def context(self, context: Context) -> None:
        self._context = context

    @abstractmethod
    def handle1(self) -> None:
        pass

    @abstractmethod
    def handle2(self) -> None:
        pass


"""
Конкретные Состояния реализуют различные модели поведения, связанные с
состоянием Контекста.
"""


class ConcreteStateA(State):
    def handle1(self) -> None:
        print("ConcreteStateA handles request1.")
        print("ConcreteStateA wants to change the state of the context.")
        self.context.transition_to(ConcreteStateB())

    def handle2(self) -> None:
        print("ConcreteStateA handles request2.")


class ConcreteStateB(State):
    def handle1(self) -> None:
        print("ConcreteStateB handles request1.")

    def handle2(self) -> None:
        print("ConcreteStateB handles request2.")
        print("ConcreteStateB wants to change the state of the context.")
        self.context.transition_to(ConcreteStateA())


if __name__ == "__main__":
    # Клиентский код.

    context = Context(ConcreteStateA())
    context.request1()
    context.request2()
