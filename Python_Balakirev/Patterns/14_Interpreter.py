"""
ПАТТЕРН: ИНТЕРПРЕТАТОР (Interpreter)

Назначение:
    Определяет представление грамматики языка и интерпретатор, использующий это
    представление для интерпретации предложений языка. Реализует специализированный
    язык для решения определенного класса задач.

Когда использовать:
    - Когда есть язык, который нужно интерпретировать, и можно представить предложения
      языка в виде абстрактного синтаксического дерева
    - Когда грамматика проста (для сложных грамматик лучше использовать парсер-генераторы)
    - Когда эффективность не является критическим фактором
    - Когда нужно легко изменять и расширять грамматику

Преимущества:
    + Легко изменять и расширять грамматику
    + Реализация грамматики проста
    + Добавление новых способов интерпретации выражений легко

Недостатки:
    - Сложные грамматики трудно поддерживать
    - Может быть неэффективным для больших выражений
    - Требует знания грамматики для понимания кода

Примеры использования:
    - Регулярные выражения: интерпретация паттернов
    - SQL: интерпретация SQL запросов
    - Скриптовые языки: интерпретация скриптов
    - Формулы: вычисление математических выражений
    - Конфигурационные файлы: интерпретация настроек

Компоненты:
    - AbstractExpression: определяет интерфейс для интерпретации
    - TerminalExpression: представляет терминальные символы грамматики
    - NonTerminalExpression: представляет нетерминальные символы
    - Context: содержит глобальную информацию для интерпретатора
"""

from __future__ import annotations
from abc import ABC, abstractmethod
from typing import List


class AbstractExpression(ABC):
    """
    Базовый интерфейс для всех выражений.
    """

    @abstractmethod
    def interpret(self, context: Context) -> int:
        pass


class Number(AbstractExpression):
    """
    Терминальное выражение для чисел.
    """

    def __init__(self, value: int) -> None:
        self._value = value

    def interpret(self, context: Context) -> int:
        return self._value


class Plus(AbstractExpression):
    """
    Нетерминальное выражение для операции сложения.
    """

    def __init__(self, left: AbstractExpression, right: AbstractExpression) -> None:
        self._left = left
        self._right = right

    def interpret(self, context: Context) -> int:
        return self._left.interpret(context) + self._right.interpret(context)


class Minus(AbstractExpression):
    """
    Нетерминальное выражение для операции вычитания.
    """

    def __init__(self, left: AbstractExpression, right: AbstractExpression) -> None:
        self._left = left
        self._right = right

    def interpret(self, context: Context) -> int:
        return self._left.interpret(context) - self._right.interpret(context)


class Multiply(AbstractExpression):
    """
    Нетерминальное выражение для операции умножения.
    """

    def __init__(self, left: AbstractExpression, right: AbstractExpression) -> None:
        self._left = left
        self._right = right

    def interpret(self, context: Context) -> int:
        return self._left.interpret(context) * self._right.interpret(context)


class Context:
    """
    Контекст содержит информацию, которая глобальна для интерпретатора.
    """

    def __init__(self) -> None:
        self._variables: dict[str, int] = {}

    def set_variable(self, name: str, value: int) -> None:
        self._variables[name] = value

    def get_variable(self, name: str) -> int:
        return self._variables.get(name, 0)


def parse_expression(expression: str, context: Context) -> AbstractExpression:
    """
    Простой парсер для арифметических выражений.
    Поддерживает операции: +, -, *
    Примеры: "1 + 2", "3 - 1", "2 * 3"
    """
    expression = expression.replace(" ", "")
    
    # Ищем операторы справа налево (для правильного порядка операций)
    for i in range(len(expression) - 1, -1, -1):
        if expression[i] == '+':
            left = parse_expression(expression[:i], context)
            right = parse_expression(expression[i+1:], context)
            return Plus(left, right)
        elif expression[i] == '-':
            left = parse_expression(expression[:i], context)
            right = parse_expression(expression[i+1:], context)
            return Minus(left, right)
    
    # Ищем умножение
    for i in range(len(expression) - 1, -1, -1):
        if expression[i] == '*':
            left = parse_expression(expression[:i], context)
            right = parse_expression(expression[i+1:], context)
            return Multiply(left, right)
    
    # Если нет операторов, это число
    try:
        return Number(int(expression))
    except ValueError:
        raise ValueError(f"Неизвестное выражение: {expression}")


if __name__ == "__main__":
    """
    Клиентский код строит дерево выражений и интерпретирует его.
    """
    context = Context()

    # Пример 1: Простое сложение
    expression1 = parse_expression("1 + 2", context)
    result1 = expression1.interpret(context)
    print(f"1 + 2 = {result1}")

    # Пример 2: Вычитание
    expression2 = parse_expression("5 - 3", context)
    result2 = expression2.interpret(context)
    print(f"5 - 3 = {result2}")

    # Пример 3: Умножение
    expression3 = parse_expression("2 * 3", context)
    result3 = expression3.interpret(context)
    print(f"2 * 3 = {result3}")

    # Пример 4: Комплексное выражение
    expression4 = parse_expression("1 + 2 * 3", context)
    result4 = expression4.interpret(context)
    print(f"1 + 2 * 3 = {result4}")
