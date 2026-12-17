# Встроенные итераторы и itertools
# ==================================
# Запуск: python examples/04_builtin_and_itertools.py

# range — не список, итерируется лениво
print("range(5):", list(range(5)))

# map — применить функцию к каждому элементу (лениво в Python 3)
doubled = map(lambda x: x * 2, [1, 2, 3])
print("map:", list(doubled))

# filter — оставить элементы, для которых func истинна
evens = filter(lambda x: x % 2 == 0, [1, 2, 3, 4])
print("filter чётные:", list(evens))

# enumerate — индекс и значение
for i, word in enumerate(["a", "b"], start=1):
    print(f"  {i}: {word}")

# zip — параллельный обход
names = ["Ann", "Bob"]
scores = [5, 4]
for name, score in zip(names, scores):
    print(f"  {name} -> {score}")

# reversed, sorted возвращают итераторы (в Py3 sorted — список, reversed — iterator)
print("reversed:", list(reversed([1, 2, 3])))

# --- itertools (стандартная библиотека) ---
from itertools import islice, count, chain

# count — бесконечный счётчик; islice ограничивает сколько взять
first_five = list(islice(count(10), 5))
print("islice(count(10), 5):", first_five)

# chain — склеить несколько итерируемых без копирования в один список
combined = list(chain([1, 2], [3, 4]))
print("chain:", combined)
