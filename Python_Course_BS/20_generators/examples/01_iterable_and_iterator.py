# Итерируемые объекты и итераторы
# ================================
# Запуск: python examples/01_iterable_and_iterator.py
# (из папки 20_generators: python examples/01_iterable_and_iterator.py)

# --- Итерируемый объект ---
# Любой объект, по которому можно написать for x in obj.
# У него есть метод __iter__() (или __getitem__ у старых последовательностей).

numbers = [10, 20, 30]

# --- Получить итератор вручную ---
it = iter(numbers)  # вызов numbers.__iter__()

# --- next() берёт следующий элемент ---
print(next(it))  # 10
print(next(it))  # 20
print(next(it))  # 30

# Следующий next(it) вызовет StopIteration — цикл for обрабатывает это сам

# --- for — это синтаксический сахар ---
print("for по списку:")
for n in numbers:
    print(n, end=" ")
print()

# --- Строка тоже итерируема (посимвольно) ---
for ch in "Py":
    print(repr(ch), end=" ")
print()

# --- range — итерируемый, но не список ---
r = range(3)
print("range как список:", list(r))
print("тип range:", type(range(3)))
