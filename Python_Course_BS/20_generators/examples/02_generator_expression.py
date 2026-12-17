# Generator expression — (выражение for ... in ...)
# =================================================
# Запуск: python examples/02_generator_expression.py

# List comprehension — весь список сразу
lst = [x * 2 for x in range(4)]
print("list:", lst)

# Generator expression — объект-генератор
gen = (x * 2 for x in range(4))
print("тип gen:", type(gen))
print("первый элемент:", next(gen))
print("остаток через list:", list(gen))

# Скобки можно опустить, если генератор — единственный аргумент функции
total = sum(x * x for x in range(5))
print("sum квадратов 0..4:", total)

# Фильтр в генераторе (аналог if в comprehension)
positives = (n for n in [-1, 2, -3, 4] if n > 0)
print("только положительные:", list(positives))

# Вложенный for
pairs = ((a, b) for a in range(2) for b in range(2))
print("пары:", list(pairs))

# Ленивость: до итерации элементы не вычисляются
def noisy():
    print("  [noisy] вычисляю элемент")
    return 42

lazy = (noisy() for _ in range(2))
print("генератор создан, элементов ещё не считали")
print("первый next:", next(lazy))
print("второй next:", next(lazy))
