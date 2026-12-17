"""
ПАТТЕРН: ЦЕПОЧКА ОБЯЗАННОСТЕЙ (Chain of Responsibility)

Назначение:
    Избегает привязки отправителя запроса к его получателю, давая возможность
    нескольким объектам обработать запрос. Связывает объекты-получатели в цепочку
    и передает запрос по цепочке, пока какой-то объект его не обработает.

Когда использовать:
    - Когда есть более одного объекта, который может обработать запрос, и обработчик
      заранее неизвестен
    - Когда нужно отправить запрос одному из нескольких объектов, не указывая
      явно получателя
    - Когда набор объектов, способных обработать запрос, должен определяться динамически
    - Когда нужно обработать запрос несколькими обработчиками в определенном порядке

Преимущества:
    + Уменьшает связанность между отправителем и получателем
    + Упрощает добавление новых обработчиков
    + Позволяет динамически формировать цепочку обработчиков
    + Обработчики могут быть организованы в любом порядке

Недостатки:
    - Нет гарантии, что запрос будет обработан
    - Может быть сложно отследить, какой обработчик обработал запрос
    - Может привести к снижению производительности из-за прохода по цепочке

Примеры использования:
    - Обработка событий в GUI (события передаются по цепочке виджетов)
    - Middleware в веб-фреймворках (обработка запросов через цепочку middleware)
    - Логирование: разные уровни логирования (DEBUG, INFO, WARNING, ERROR)
    - Валидация: проверка данных через цепочку валидаторов
    - Обработка исключений: передача исключения по цепочке обработчиков

Алгоритм работы:
    1. Клиент отправляет запрос первому обработчику в цепочке
    2. Обработчик проверяет, может ли он обработать запрос
    3. Если да - обрабатывает и возвращает результат
    4. Если нет - передает запрос следующему обработчику
    5. Процесс повторяется до обработки или конца цепочки
"""

from __future__ import annotations
from abc import ABC, abstractmethod
from typing import Optional


class Handler(ABC):
    """
    Интерфейс Обработчика объявляет метод построения цепочки обработчиков. Он
    также объявляет метод для выполнения запроса.
    """

    @abstractmethod
    def set_next(self, handler: Handler) -> Handler:
        pass

    @abstractmethod
    def handle(self, request: str) -> Optional[str]:
        pass


class AbstractHandler(Handler):
    """
    Поведение цепочки по умолчанию может быть реализовано внутри базового класса
    обработчика.
    """

    _next_handler: Optional[Handler] = None

    def set_next(self, handler: Handler) -> Handler:
        self._next_handler = handler
        # Возврат обработчика отсюда позволит связать обработчики простым
        # способом, вот так:
        # monkey.set_next(squirrel).set_next(dog)
        return handler

    @abstractmethod
    def handle(self, request: str) -> Optional[str]:
        if self._next_handler:
            return self._next_handler.handle(request)
        return None


"""
Все Конкретные Обработчики либо обрабатывают запрос, либо передают его
следующему обработчику в цепочке.
"""


class MonkeyHandler(AbstractHandler):
    def handle(self, request: str) -> Optional[str]:
        if request == "Banana":
            return f"Monkey: I'll eat the {request}"
        else:
            return super().handle(request)


class SquirrelHandler(AbstractHandler):
    def handle(self, request: str) -> Optional[str]:
        if request == "Nut":
            return f"Squirrel: I'll eat the {request}"
        else:
            return super().handle(request)


class DogHandler(AbstractHandler):
    def handle(self, request: str) -> Optional[str]:
        if request == "MeatBall":
            return f"Dog: I'll eat the {request}"
        else:
            return super().handle(request)


def client_code(handler: Handler) -> None:
    """
    Обычно клиентский код приспособлен для работы с единственным обработчиком. В
    большинстве случаев клиенту даже неизвестно, что этот обработчик является
    частью цепочки.
    """

    for food in ["Nut", "Banana", "Cup of coffee"]:
        print(f"\nClient: Who wants a {food}?")
        result = handler.handle(food)
        if result:
            print(f"  {result}", end="")
        else:
            print(f"  {food} was left untouched.", end="")


if __name__ == "__main__":
    monkey = MonkeyHandler()
    squirrel = SquirrelHandler()
    dog = DogHandler()

    monkey.set_next(squirrel).set_next(dog)

    # Клиент должен иметь возможность отправлять запрос любому обработчику, а не
    # только первому в цепочке.
    print("Chain: Monkey > Squirrel > Dog")
    client_code(monkey)
    print("\n")

    print("Subchain: Squirrel > Dog")
    client_code(squirrel)
