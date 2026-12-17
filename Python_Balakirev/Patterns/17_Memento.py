"""
ПАТТЕРН: СНИМОК (Memento)

Назначение:
    Не нарушая инкапсуляции, фиксирует и выносит за пределы объекта его внутреннее
    состояние, чтобы позднее можно было восстановить объект в этом состоянии.
    Позволяет сохранять и восстанавливать состояние объекта.

Когда использовать:
    - Когда нужно сохранять состояние объекта для последующего восстановления
    - Когда прямое получение состояния нарушает инкапсуляцию объекта
    - Когда нужно реализовать механизм отмены операций (undo/redo)
    - Когда нужно сохранять контрольные точки состояния объекта
    - Когда нужно реализовать транзакции с возможностью отката

Преимущества:
    + Не нарушает инкапсуляцию объекта
    + Упрощает восстановление состояния объекта
    + Позволяет реализовать отмену операций
    + Позволяет сохранять историю состояний

Недостатки:
    - Может потреблять много памяти при большом количестве снимков
    - Может быть сложно реализовать для объектов с циклическими ссылками
    - Может быть сложно управлять жизненным циклом снимков

Примеры использования:
    - Редакторы: сохранение и восстановление состояния документа
    - Игры: сохранение игры и загрузка сохранений
    - Транзакции БД: сохранение состояния для отката
    - Отмена операций: реализация undo/redo
    - Конфигурация: сохранение и восстановление настроек

Компоненты:
    - Originator: объект, состояние которого нужно сохранить
    - Memento: хранит состояние Originator
    - Caretaker: управляет снимками (сохраняет и восстанавливает)
"""

from __future__ import annotations
from abc import ABC, abstractmethod
from datetime import datetime
from typing import List


class Memento(ABC):
    """
    Интерфейс Снимка определяет способ извлечения метаданных снимка, таких как
    дата создания или название. Однако он не раскрывает состояние Создателя.
    """

    @abstractmethod
    def get_name(self) -> str:
        pass

    @abstractmethod
    def get_date(self) -> str:
        pass


class ConcreteMemento(Memento):
    def __init__(self, state: str) -> None:
        self._state = state
        self._date = str(datetime.now())[:19]

    def get_state(self) -> str:
        """
        Создатель использует этот метод, когда восстанавливает своё состояние.
        """
        return self._state

    def get_name(self) -> str:
        """
        Остальные методы используются Опекуном для отображения метаданных.
        """
        return f"{self._date} / ({self._state[0:9]}...)"

    def get_date(self) -> str:
        return self._date


class Originator:
    """
    Создатель содержит некоторое важное состояние, которое может со временем
    меняться. Он также объявляет метод сохранения состояния внутри снимка и метод
    восстановления состояния из него.
    """

    def __init__(self, state: str) -> None:
        self._state = state
        print(f"Originator: My initial state is: {self._state}")

    def do_something(self) -> None:
        print("Originator: I'm doing something important.")
        self._state = self._generate_random_string(30)
        print(f"Originator: and my state has changed to: {self._state}")

    def _generate_random_string(self, length: int = 10) -> str:
        return "".join([chr(65 + i % 26) for i in range(length)])

    def save(self) -> Memento:
        """
        Сохраняет текущее состояние внутри снимка.
        """
        return ConcreteMemento(self._state)

    def restore(self, memento: Memento) -> None:
        """
        Восстанавливает состояние Создателя из объекта снимка.
        """
        self._state = memento.get_state()
        print(f"Originator: My state has changed to: {self._state}")


class Caretaker:
    """
    Опекун не зависит от класса Конкретного Снимка. Таким образом, он не имеет
    доступа к состоянию создателя, хранящемуся внутри снимка. Он работает со
    всеми снимками через базовый интерфейс Снимка.
    """

    def __init__(self, originator: Originator) -> None:
        self._mementos: List[Memento] = []
        self._originator = originator

    def backup(self) -> None:
        print("\nCaretaker: Saving Originator's state...")
        self._mementos.append(self._originator.save())

    def undo(self) -> None:
        if not len(self._mementos):
            return

        memento = self._mementos.pop()
        print(f"Caretaker: Restoring state to: {memento.get_name()}")
        try:
            self._originator.restore(memento)
        except Exception:
            self.undo()

    def show_history(self) -> None:
        print("Caretaker: Here's the list of mementos:")
        for memento in self._mementos:
            print(memento.get_name())


if __name__ == "__main__":
    originator = Originator("Super-duper-super-puper-super.")
    caretaker = Caretaker(originator)

    caretaker.backup()
    originator.do_something()

    caretaker.backup()
    originator.do_something()

    caretaker.backup()
    originator.do_something()

    print()
    caretaker.show_history()

    print("\nClient: Now, let's rollback!\n")
    caretaker.undo()

    print("\nClient: Once more!\n")
    caretaker.undo()
