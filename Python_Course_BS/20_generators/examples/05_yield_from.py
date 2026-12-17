# yield from — делегирование другому итерируемому
# ================================================
# Запуск: python examples/05_yield_from.py


def sub_gen():
  yield 1
  yield 2


def main_old():
    """Без yield from — вручную перебираем вложенный генератор."""
    for value in sub_gen():
        yield value


def main_new():
    """yield from передаёт все значения из sub_gen наружу."""
    yield from sub_gen()
    yield 3


print("main_old:", list(main_old()))
print("main_new:", list(main_new()))


def chain_two(a, b):
    yield from a
    yield from b


print("chain_two:", list(chain_two([10, 20], [30])))

# Практика: flatten одного уровня вложенности
def flatten_one_level(matrix):
    for row in matrix:
        yield from row


matrix = [[1, 2], [3, 4]]
print("flatten:", list(flatten_one_level(matrix)))
