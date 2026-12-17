"""
ПАТТЕРН: ИТЕРАТОР (Iterator)

Назначение:
    Предоставляет способ последовательного доступа ко всем элементам составного объекта,
    не раскрывая его внутреннего представления. Позволяет обходить элементы коллекции
    без знания ее внутренней структуры.

Когда использовать:
    - Когда нужно обеспечить единообразный способ обхода различных структур данных
    - Когда нужно скрыть внутреннюю структуру коллекции от клиента
    - Когда нужно поддерживать несколько способов обхода одной коллекции
    - Когда нужно обеспечить полиморфный обход коллекций

Преимущества:
    + Упрощает интерфейс коллекции
    + Поддерживает несколько способов обхода
    + Позволяет обходить коллекцию, не раскрывая ее структуру
    + Упрощает добавление новых способов обхода

Недостатки:
    - Может быть избыточным для простых коллекций
    - Может снизить производительность по сравнению с прямым доступом

Примеры использования:
    - Коллекции: обход списков, словарей, множеств
    - Деревья: обход узлов дерева (pre-order, in-order, post-order)
    - Графы: обход вершин графа (BFS, DFS)
    - Файлы: построчное чтение файла
    - Python: встроенная поддержка через протокол итераторов

Примечание:
    В Python паттерн Iterator встроен в язык через протокол итераторов:
    - __iter__() возвращает объект-итератор
    - __next__() возвращает следующий элемент
    - collections.abc.Iterator и Iterable предоставляют базовые интерфейсы
"""

from __future__ import annotations
from collections.abc import Iterator, Iterable
from typing import Any, List


class AlphabeticalOrderIterator(Iterator):
    """
    Конкретные Итераторы реализуют различные алгоритмы обхода. Эти классы
    постоянно хранят текущее положение обхода.
    """

    """
    Атрибут _position хранит текущее положение обхода. У итератора может быть
    множество других полей для хранения состояния итерации, особенно когда он
    должен работать с определённым типом коллекции.
    """
    _position: int = None

    """
    Этот атрибут указывает направление обхода.
    """
    _reverse: bool = False

    def __init__(self, collection: WordsCollection, reverse: bool = False) -> None:
        self._collection = collection
        self._reverse = reverse
        self._position = -1 if reverse else 0

    def __next__(self):
        """
        Метод __next__() должен вернуть следующий элемент в очереди. При
        достижении конца коллекции инициируется исключение StopIteration.
        """
        try:
            value = self._collection[self._position]
            self._position += -1 if self._reverse else 1
        except IndexError:
            raise StopIteration()

        return value


class WordsCollection(Iterable):
    """
    Конкретные Коллекции предоставляют один или несколько методов для получения
    новых экземпляров итератора, совместимых с классом коллекции.
    """

    def __init__(self, collection: List[Any] = []) -> None:
        self._collection = collection

    def __iter__(self) -> AlphabeticalOrderIterator:
        """
        Метод __iter__() возвращает объект итератора, по умолчанию мы возвращаем
        итератор с сортировкой по возрастанию.
        """
        return AlphabeticalOrderIterator(self._collection)

    def get_reverse_iterator(self) -> AlphabeticalOrderIterator:
        return AlphabeticalOrderIterator(self._collection, True)

    def add_item(self, item: Any):
        self._collection.append(item)


if __name__ == "__main__":
    """
    Клиентский код может знать или не знать о Конкретном Итераторе или классах
    Коллекций, в зависимости от уровня косвенности, который вы хотите сохранить
    в своей программе.
    """
    collection = WordsCollection()
    collection.add_item("First")
    collection.add_item("Second")
    collection.add_item("Third")

    print("Straight traversal:")
    print("\n".join(collection))
    print("")

    print("Reverse traversal:")
    print("\n".join(collection.get_reverse_iterator()), end="")
