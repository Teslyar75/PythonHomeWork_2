# Lambda-функции в Python
# Примеры с комментариями
# lambda — анонимная (безымянная) функция в одну строку.
# Синтаксис: lambda аргументы: выражение

# ============================================================
# БАЗОВЫЙ СИНТАКСИС
# ============================================================

# Простая lambda — один аргумент
square = lambda x: x ** 2
print(square(5))  # 25

# Эквивалент обычной функции:
# def square(x):
#     return x ** 2

# Lambda без присваивания — вызов сразу
print((lambda x: x + 10)(5))  # 15

# Два аргумента
add = lambda a, b: a + b
print(add(3, 7))  # 10

# Три и более аргументов
mul_three = lambda a, b, c: a * b * c
print(mul_three(2, 3, 4))  # 24

# Без аргументов — нельзя! lambda всегда требует хотя бы один аргумент

# ============================================================
# LAMBDA С map()
# ============================================================
# map(func, iterable) — применить функцию к каждому элементу

# Квадраты чисел
nums = [1, 2, 3, 4, 5]
squares = list(map(lambda x: x ** 2, nums))
print(squares)  # [1, 4, 9, 16, 25]

# Удвоение
doubled = list(map(lambda x: x * 2, nums))
print(doubled)  # [2, 4, 6, 8, 10]

# Преобразование в строку
strings = list(map(lambda x: str(x), nums))
print(strings)  # ['1', '2', '3', '4', '5']

# map с несколькими списками — lambda принимает несколько аргументов
a = [1, 2, 3]
b = [10, 20, 30]
sums = list(map(lambda x, y: x + y, a, b))
print(sums)  # [11, 22, 33]

# ============================================================
# LAMBDA С filter()
# ============================================================
# filter(func, iterable) — оставить только те элементы, для которых func возвращает True

# Чётные числа
nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
evens = list(filter(lambda x: x % 2 == 0, nums))
print(evens)  # [2, 4, 6, 8, 10]

# Положительные числа
numbers = [-5, 3, -1, 8, 0, -2]
positive = list(filter(lambda x: x > 0, numbers))
print(positive)  # [3, 8]

# Непустые строки
words = ["hello", "", "world", "", "!"]
non_empty = list(filter(lambda x: len(x) > 0, words))
print(non_empty)  # ['hello', 'world', '!']

# Строки длиннее 3 символов
long_words = list(filter(lambda x: len(x) > 3, ["cat", "python", "go", "java"]))
print(long_words)  # ['python', 'java']

# ============================================================
# LAMBDA С sorted()
# ============================================================
# sorted(iterable, key=func) — сортировка по ключу, возвращаемому функцией

# Сортировка по длине строки
words = ["python", "go", "java", "c"]
by_length = sorted(words, key=lambda x: len(x))
print(by_length)  # ['c', 'go', 'java', 'python']

# Сортировка по последнему символу
by_last = sorted(words, key=lambda x: x[-1])
print(by_last)  # ['java', 'go', 'python', 'c']

# Сортировка кортежей по второму элементу
pairs = [(1, 9), (2, 1), (3, 5)]
sorted_pairs = sorted(pairs, key=lambda x: x[1])
print(sorted_pairs)  # [(2, 1), (3, 5), (1, 9)]

# Сортировка словаря по значениям
d = {"a": 3, "b": 1, "c": 2}
sorted_items = sorted(d.items(), key=lambda x: x[1])
print(sorted_items)  # [('b', 1), ('c', 2), ('a', 3)]

# Сортировка по модулю (абсолютному значению)
nums = [-5, 2, -8, 1, 9]
by_abs = sorted(nums, key=lambda x: abs(x))
print(by_abs)  # [1, 2, -5, -8, 9]

# ============================================================
# LAMBDA С reduce() (functools)
# ============================================================
# reduce(func, iterable) — последовательное применение функции для «свёртки»

from functools import reduce

# Сумма всех элементов
nums = [1, 2, 3, 4, 5]
total = reduce(lambda a, b: a + b, nums)
print(total)  # 15

# Произведение
product = reduce(lambda a, b: a * b, nums)
print(product)  # 120

# Поиск максимума
maximum = reduce(lambda a, b: a if a > b else b, nums)
print(maximum)  # 5

# Объединение строк
words = ["Hello", " ", "World"]
joined = reduce(lambda a, b: a + b, words)
print(joined)  # "Hello World"

# ============================================================
# LAMBDA С УСЛОВИЕМ
# ============================================================
# Тернарный оператор в lambda: x if условие else y

# Чётное → удвоить, нечётное → оставить
nums = [1, 2, 3, 4, 5]
result = list(map(lambda x: x * 2 if x % 2 == 0 else x, nums))
print(result)  # [1, 4, 3, 8, 5]

# Отрицательные в 0
numbers = [-1, 2, -3, 4]
non_neg = list(map(lambda x: x if x >= 0 else 0, numbers))
print(non_neg)  # [0, 2, 0, 4]

# Строка: короткая → оставить, длинная → обрезать
truncate = lambda s, n: s[:n] if len(s) > n else s
print(truncate("hello", 3))   # "hel"
print(truncate("hi", 5))      # "hi"

# ============================================================
# LAMBDA В СПИСКОВЫХ ВЫРАЖЕНИЯХ
# ============================================================

# Квадраты через list comprehension (часто предпочтительнее lambda + map)
squares = [x ** 2 for x in range(5)]
print(squares)  # [0, 1, 4, 9, 16]

# То же через map + lambda
squares_map = list(map(lambda x: x ** 2, range(5)))
print(squares_map)  # [0, 1, 4, 9, 16]

# Фильтр через list comprehension
evens = [x for x in nums if x % 2 == 0]

# ============================================================
# LAMBDA С ЗАМЫКАНИЕМ (осторожно!)
# ============================================================
# Проблема: переменная в цикле захватывается по ссылке

# Неправильно — все lambda ссылаются на последнее значение i
funcs = [lambda: i for i in range(3)]
# print([f() for f in funcs])  # [2, 2, 2] — не [0, 1, 2]!

# Правильно — использовать значение по умолчанию
funcs = [lambda x=i: x for i in range(3)]
print([f() for f in funcs])  # [0, 1, 2]

# ============================================================
# СРАВНЕНИЕ: LAMBDA vs ОБЫЧНЫЕ ФУНКЦИИ (def)
# ============================================================

# Один и тот же результат — разные способы записи

# Lambda (анонимная, одна строка)
square_lambda = lambda x: x ** 2
print(square_lambda(5))  # 25

# Обычная функция (именованная, может быть многострочной)
def square_def(x):
    return x ** 2
print(square_def(5))  # 25

# --- С map ---
nums = [1, 2, 3, 4, 5]
# Lambda
result_lambda = list(map(lambda x: x ** 2, nums))
# def
def square(x):
    return x ** 2
result_def = list(map(square, nums))
print(result_lambda == result_def)  # True

# --- Сложная логика: lambda НЕ подходит ---
# Lambda — только одно выражение, трудно читать
check = lambda x: "чётное" if x % 2 == 0 else "нечётное"
print(check(4))  # "чётное"

# def — понятнее для сложной логики
def check_parity(x):
    """Возвращает чётность числа. Документация возможна только в def."""
    if x % 2 == 0:
        return "чётное"
    else:
        return "нечётное"
print(check_parity(4))  # "чётное"

# --- Имя и отладка ---
# Lambda: print(square_lambda) → <lambda> (нет информативного имени)
# def: print(square_def) → square_def (есть имя)

# --- Сводная таблица ---
# | Критерий          | lambda              | def                     |
# |-------------------|---------------------|-------------------------|
# | Синтаксис         | Одна строка         | Много строк             |
# | Имя               | Нет (анонимная)     | Есть                    |
# | Docstring         | Нельзя              | Можно                   |
# | Присваивание      | Нельзя              | Можно                   |
# | Циклы, try/except | Нельзя              | Можно                   |
# | Возврат           | Неявный (выражение) | return                  |
# | Использование     | Короткие callback   | Любая логика            |

# ============================================================
# ОГРАНИЧЕНИЯ LAMBDA
# ============================================================
# — Только одно выражение (нельзя несколько строк)
# — Нельзя использовать присваивание (=)
# — Нельзя использовать return (возвращается результат выражения)
# — Нельзя использовать циклы for/while, try/except и т.д.
#
# Сложная логика — используйте обычную def функцию

# ============================================================
# КОГДА ИСПОЛЬЗОВАТЬ LAMBDA
# ============================================================
# ✅ Короткие одноразовые функции для map, filter, sorted, key
# ✅ Когда функция передаётся как аргумент и используется один раз
# ❌ Сложная логика — def
# ❌ Нужна документация (docstring) — def
# ❌ Функция используется в нескольких местах — def (с именем)
