"""
ПАТТЕРН: ПРИСПОСОБЛЕНЕЦ (Flyweight)

Назначение:
    Использует разделение для эффективной поддержки большого количества мелких объектов.
    Разделяет состояние объекта на внутреннее (неизменяемое, общее) и внешнее
    (изменяемое, уникальное). Внутреннее состояние хранится в объекте-приспособленце,
    внешнее передается клиентом при вызове методов.

Когда использовать:
    - Когда приложение использует большое количество объектов
    - Когда стоимость хранения высока из-за большого количества объектов
    - Когда большинство состояний объектов можно сделать внешними
    - Когда группы объектов можно заменить несколькими разделяемыми объектами
    - Когда приложение не зависит от идентичности объектов

Преимущества:
    + Экономит память за счет разделения общего состояния
    + Уменьшает количество создаваемых объектов
    + Улучшает производительность при работе с большим количеством объектов
    + Позволяет эффективно работать с большими структурами данных

Недостатки:
    - Увеличивает сложность кода
    - Требует разделения состояния на внутреннее и внешнее
    - Может быть сложно найти и разделить общее состояние
    - Может усложнить отладку из-за разделения состояния

Примеры использования:
    - Текстовые редакторы: разделение символов (внутреннее) и форматирования (внешнее)
    - Игры: разделение графики врагов (внутреннее) и позиции (внешнее)
    - GUI: разделение стилей виджетов (внутреннее) и позиции (внешнее)
    - Кэширование: разделение данных (внутреннее) и метаданных (внешнее)

Состояния:
    - Внутреннее (intrinsic): неизменяемое, общее для многих объектов
    - Внешнее (extrinsic): изменяемое, уникальное для каждого объекта
"""

from __future__ import annotations
from abc import ABC, abstractmethod
from typing import Dict


class Flyweight(ABC):
    """
    Легковес хранит общую часть состояния (также называемую внутренним
    состоянием), которая принадлежит нескольким реальным бизнес-объектам.
    Легковес принимает оставшуюся часть состояния (внешнее состояние, уникальное
    для каждого объекта) через его параметры метода.
    """

    @abstractmethod
    def operation(self, extrinsic_state: str) -> None:
        pass


class ConcreteFlyweight(Flyweight):
    """
    Конкретный Легковес реализует интерфейс Легковеса и добавляет хранилище для
    внутреннего состояния. Конкретный Легковес должен быть совместно используемым
    объектом. Любое сохраняемое им состояние должно быть внутренним, то есть
    не зависящим от контекста Легковеса.
    """

    def __init__(self, intrinsic_state: str) -> None:
        self._intrinsic_state = intrinsic_state

    def operation(self, extrinsic_state: str) -> None:
        print(f"ConcreteFlyweight: Внутреннее состояние: {self._intrinsic_state}, "
              f"Внешнее состояние: {extrinsic_state}")


class FlyweightFactory:
    """
    Фабрика Легковесов создает объекты-Легковесы и управляет ими. Она
    обеспечивает правильное разделение легковесов. Когда клиент запрашивает
    легковес, фабрика либо возвращает существующий экземпляр, либо создает новый,
    если его ещё нет.
    """

    _flyweights: Dict[str, Flyweight] = {}

    def __init__(self, initial_flyweights: Dict[str, str]) -> None:
        for key, value in initial_flyweights.items():
            self._flyweights[key] = ConcreteFlyweight(value)

    def get_flyweight(self, key: str) -> Flyweight:
        """
        Возвращает существующий Легковес с заданным ключом или создает новый.
        """
        if key not in self._flyweights:
            print(f"FlyweightFactory: Не могу найти легковес {key}, создаю новый.")
            self._flyweights[key] = ConcreteFlyweight(key)
        else:
            print(f"FlyweightFactory: Переиспользую существующий легковес {key}.")
        return self._flyweights[key]

    def list_flyweights(self) -> None:
        count = len(self._flyweights)
        print(f"FlyweightFactory: У меня {count} легковесов:")
        print("\n".join(map(str, self._flyweights.keys())), end="")


def add_car_to_police_database(
    factory: FlyweightFactory, plates: str, owner: str,
    brand: str, model: str, color: str
) -> None:
    print("\n\nClient: Добавляю машину в базу данных.")
    flyweight = factory.get_flyweight(f"{brand}_{model}_{color}")
    # Клиентский код либо сохраняет, либо вычисляет внешнее состояние и
    # передает его методам легковеса.
    flyweight.operation(f"Владелец: {owner}, Номер: {plates}")


if __name__ == "__main__":
    """
    Клиентский код обычно создает кучу предварительно заполненных легковесов на
    этапе инициализации приложения.
    """

    factory = FlyweightFactory({
        "Chevrolet_Camaro2018_pink": "Chevrolet, Camaro2018, pink",
        "Mercedes_Benz_C200_black": "Mercedes Benz, C200, black",
        "BMW_M5_red": "BMW, Series 5, red",
    })

    factory.list_flyweights()

    add_car_to_police_database(
        factory, "CL234IR", "James Doe", "BMW", "M5", "red")

    add_car_to_police_database(
        factory, "CL234IR", "James Doe", "BMW", "X1", "red")

    print("\n")

    factory.list_flyweights()
