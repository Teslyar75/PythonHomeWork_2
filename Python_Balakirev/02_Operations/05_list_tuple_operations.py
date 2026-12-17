# Операции со списками (list) и кортежами (tuple)

rasdelitel = "─" * 70
print(rasdelitel)
print("ОПЕРАЦИИ СО СПИСКАМИ (LIST)")
print(rasdelitel)

# Создание списков
numbers = [1, 2, 3, 4, 5]
mixed = [1, "text", 3.14, True, None]
empty = []

print(f"Список чисел: {numbers}")
print(f"Смешанный список: {mixed}")
print(f"Пустой список: {empty}")

print(rasdelitel)
print("ДОСТУП К ЭЛЕМЕНТАМ")
print(rasdelitel)

fruits = ["яблоко", "банан", "апельсин", "груша", "киви"]
print(f"Список фруктов: {fruits}")
print()

# Доступ по индексу (начинается с 0)
print(f"Первый элемент fruits[0]: {fruits[0]}")
print(f"Второй элемент fruits[1]: {fruits[1]}")
print(f"Последний элемент fruits[-1]: {fruits[-1]}")  # -1 = последний
print(f"Предпоследний fruits[-2]: {fruits[-2]}")      # -2 = предпоследний

# Длина списка
print(f"\nДлина списка len(fruits): {len(fruits)}")

print(rasdelitel)
print("СРЕЗЫ (SLICING)")
print(rasdelitel)

numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
print(f"Исходный список: {numbers}")
print()

# [start:end] - от start до end (не включая end)
print(f"numbers[2:5]: {numbers[2:5]}")      # [2, 3, 4]

# [start:] - от start до конца
print(f"numbers[5:]: {numbers[5:]}")        # [5, 6, 7, 8, 9]

# [:end] - от начала до end
print(f"numbers[:4]: {numbers[:4]}")        # [0, 1, 2, 3]

# [start:end:step] - с шагом step
print(f"numbers[::2]: {numbers[::2]}")      # [0, 2, 4, 6, 8] (каждый второй)
print(f"numbers[1::2]: {numbers[1::2]}")    # [1, 3, 5, 7, 9] (нечётные)

# Реверс списка
print(f"numbers[::-1]: {numbers[::-1]}")    # [9, 8, 7, 6, 5, 4, 3, 2, 1, 0]

# Копирование списка через срез
copy = numbers[:]
print(f"Копия numbers[:]: {copy}")

print(rasdelitel)
print("ИЗМЕНЕНИЕ СПИСКА")
print(rasdelitel)

fruits = ["яблоко", "банан", "апельсин"]
print(f"Исходный список: {fruits}")
print()

# Изменение элемента по индексу
fruits[1] = "манго"
print(f"После fruits[1] = 'манго': {fruits}")

# Изменение среза
fruits[0:2] = ["груша", "киви", "персик"]
print(f"После fruits[0:2] = ['груша', 'киви', 'персик']: {fruits}")

print(rasdelitel)
print("ДОБАВЛЕНИЕ ЭЛЕМЕНТОВ")
print(rasdelitel)

numbers = [1, 2, 3]
print(f"Исходный список: {numbers}")
print()

# append() - добавить элемент в конец
numbers.append(4)
print(f"После append(4): {numbers}")

numbers.append(5)
print(f"После append(5): {numbers}")

# insert(index, item) - вставить элемент на позицию
numbers.insert(0, 0)  # вставить 0 в начало
print(f"После insert(0, 0): {numbers}")

numbers.insert(3, 2.5)  # вставить 2.5 на индекс 3
print(f"После insert(3, 2.5): {numbers}")

# extend() - добавить все элементы из другого списка
numbers.extend([6, 7, 8])
print(f"После extend([6, 7, 8]): {numbers}")

# Конкатенация списков через +
list1 = [1, 2, 3]
list2 = [4, 5, 6]
result = list1 + list2
print(f"\n[1, 2, 3] + [4, 5, 6] = {result}")

# Повторение списка через *
result = [1, 2] * 3
print(f"[1, 2] * 3 = {result}")

print(rasdelitel)
print("УДАЛЕНИЕ ЭЛЕМЕНТОВ")
print(rasdelitel)

fruits = ["яблоко", "банан", "апельсин", "груша", "киви"]
print(f"Исходный список: {fruits}")
print()

# remove(item) - удалить первое вхождение элемента
fruits.remove("банан")
print(f"После remove('банан'): {fruits}")

# pop() - удалить и вернуть последний элемент
last = fruits.pop()
print(f"После pop(): {fruits}, удалён: '{last}'")

# pop(index) - удалить и вернуть элемент по индексу
first = fruits.pop(0)
print(f"После pop(0): {fruits}, удалён: '{first}'")

# del - удалить элемент по индексу
del fruits[1]
print(f"После del fruits[1]: {fruits}")

# clear() - очистить весь список
temp = [1, 2, 3, 4, 5]
print(f"\nСписок до clear(): {temp}")
temp.clear()
print(f"Список после clear(): {temp}")

print("\n" + rasdelitel)
print("ПОИСК И ПРОВЕРКА")
print(rasdelitel)

numbers = [10, 20, 30, 40, 20, 50]
print(f"Список: {numbers}")
print()

# in - проверка наличия элемента
print(f"20 в списке: {20 in numbers}")      # True
print(f"25 в списке: {25 in numbers}")      # False

# not in
print(f"100 не в списке: {100 not in numbers}")  # True

# index(item) - найти индекс первого вхождения
index = numbers.index(20)
print(f"\nИндекс первого 20: {index}")

# count(item) - подсчитать количество вхождений
count = numbers.count(20)
print(f"Количество 20 в списке: {count}")

print("\n" + rasdelitel)
print("СОРТИРОВКА")
print(rasdelitel)

numbers = [5, 2, 8, 1, 9, 3]
print(f"Исходный список: {numbers}")
print()

# sort() - сортировать список на месте (изменяет оригинал)
numbers.sort()
print(f"После sort(): {numbers}")

# sort(reverse=True) - сортировка по убыванию
numbers.sort(reverse=True)
print(f"После sort(reverse=True): {numbers}")

# sorted() - вернуть новый отсортированный список (не изменяет оригинал)
original = [5, 2, 8, 1, 9]
sorted_list = sorted(original)
print(f"\nОригинал: {original}")
print(f"sorted(original): {sorted_list}")

# reverse() - перевернуть список
numbers = [1, 2, 3, 4, 5]
print(f"\nСписок до reverse(): {numbers}")
numbers.reverse()
print(f"После reverse(): {numbers}")

# Сортировка строк
words = ["яблоко", "банан", "апельсин", "груша"]
words.sort()
print(f"\nСлова после sort(): {words}")

print("\n" + rasdelitel)
print("СПИСКОВЫЕ ВКЛЮЧЕНИЯ (LIST COMPREHENSIONS)")
print(rasdelitel)

# Создание списка через цикл
squares = [x**2 for x in range(10)]
print(f"Квадраты чисел 0-9: {squares}")
# В Python: [x**2 for x in range(10)] - генератор списка (list comprehension)
# В C, C++: нужен цикл for с push_back/append
# В C#: Enumerable.Range(0, 10).Select(x => x * x).ToList() (LINQ)
# В Go: нужен цикл for с append
# В JavaScript: Array.from({length: 10}, (_, i) => i**2) или [...Array(10)].map((_, i) => i**2)
# Python list comprehension - самый читаемый и компактный синтаксис

# С условием
even_numbers = [x for x in range(20) if x % 2 == 0]
print(f"Чётные числа 0-19: {even_numbers}")

# Преобразование
words = ["hello", "world", "python"]
upper_words = [word.upper() for word in words]
print(f"Слова в верхнем регистре: {upper_words}")

# Условие if-else
numbers = [1, 2, 3, 4, 5, 6]
result = ["чётное" if x % 2 == 0 else "нечётное" for x in numbers]
print(f"Чётность чисел: {result}")

print("\n" + rasdelitel)
print("РАБОТА С ВЛОЖЕННЫМИ СПИСКАМИ")
print(rasdelitel)

# Двумерный список (матрица)
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print("Матрица:")
for row in matrix:
    print(row)

# Доступ к элементам
print(f"\nЭлемент [0][0]: {matrix[0][0]}")  # 1
print(f"Элемент [1][2]: {matrix[1][2]}")    # 6
print(f"Элемент [2][1]: {matrix[2][1]}")    # 8

# Сглаживание вложенного списка
flat = [item for row in matrix for item in row]
print(f"\nСглаженный список: {flat}")

print("\n" + rasdelitel)
print("ОПЕРАЦИИ С КОРТЕЖАМИ (TUPLE)")
print(rasdelitel)

# Кортежи - неизменяемые последовательности
# Создание кортежей
numbers_tuple = (1, 2, 3, 4, 5)
mixed_tuple = (1, "text", 3.14, True)
single_item = (42,)  # Запятая обязательна для одного элемента!
empty_tuple = ()

print(f"Кортеж чисел: {numbers_tuple}")
print(f"Смешанный кортеж: {mixed_tuple}")
print(f"Кортеж с одним элементом: {single_item}")
print(f"Пустой кортеж: {empty_tuple}")

# Без скобок (tuple packing)
coordinates = 10, 20, 30
print(f"\nКоординаты без скобок: {coordinates}")
print(f"Тип: {type(coordinates)}")

print("\n" + rasdelitel)
print("ДОСТУП К ЭЛЕМЕНТАМ КОРТЕЖА")
print(rasdelitel)

fruits_tuple = ("яблоко", "банан", "апельсин", "груша")
print(f"Кортеж фруктов: {fruits_tuple}")
print()

# Доступ по индексу (как у списков)
print(f"Первый элемент: {fruits_tuple[0]}")
print(f"Последний элемент: {fruits_tuple[-1]}")

# Срезы
print(f"Срез [1:3]: {fruits_tuple[1:3]}")

# Длина
print(f"Длина кортежа: {len(fruits_tuple)}")

print("\n" + rasdelitel)
print("НЕИЗМЕНЯЕМОСТЬ КОРТЕЖА")
print(rasdelitel)

numbers_tuple = (1, 2, 3, 4, 5)
print(f"Кортеж: {numbers_tuple}")
print()

# ❌ Нельзя изменить элемент
try:
    numbers_tuple[0] = 10
except TypeError as e:
    print(f"Ошибка при попытке изменить: {e}")

# ❌ Нельзя добавить элемент
try:
    numbers_tuple.append(6)
except AttributeError as e:
    print(f"Ошибка при попытке добавить: {e}")

# ✅ Можно переприсвоить всю переменную
numbers_tuple = (10, 20, 30)
print(f"\nНовый кортеж: {numbers_tuple}")

print("\n" + rasdelitel)
print("ОПЕРАЦИИ С КОРТЕЖАМИ")
print(rasdelitel)

tuple1 = (1, 2, 3)
tuple2 = (4, 5, 6)

# Конкатенация
result = tuple1 + tuple2
print(f"{tuple1} + {tuple2} = {result}")

# Повторение
result = (1, 2) * 3
print(f"(1, 2) * 3 = {result}")

# Проверка наличия
print(f"\n2 в кортеже {tuple1}: {2 in tuple1}")
print(f"10 в кортеже {tuple1}: {10 in tuple1}")

# Методы кортежа (всего 2!)
numbers = (1, 2, 3, 2, 4, 2, 5)
print(f"\nКортеж: {numbers}")
print(f"count(2): {numbers.count(2)}")      # Подсчёт вхождений
print(f"index(4): {numbers.index(4)}")      # Найти индекс

print("\n" + rasdelitel)
print("РАСПАКОВКА КОРТЕЖЕЙ")
print(rasdelitel)

# Распаковка - присваивание элементов переменным
point = (10, 20, 30)
x, y, z = point
print(f"Кортеж: {point}")
print(f"x = {x}, y = {y}, z = {z}")

# Обмен значений через кортежи
a = 5
b = 10
print(f"\nДо обмена: a = {a}, b = {b}")
a, b = b, a  # Обмен без временной переменной!
print(f"После обмена: a = {a}, b = {b}")

# Распаковка с * (rest)
numbers = (1, 2, 3, 4, 5)
first, *middle, last = numbers
print(f"\nКортеж: {numbers}")
print(f"first = {first}, middle = {middle}, last = {last}")

# Игнорирование значений через _
person = ("Иван", 25, "Москва")
name, _, city = person
print(f"\nЗначение возраста проигнорировано: name = {name}, city = {city}")

print("\n" + rasdelitel)
print("КОГДА ИСПОЛЬЗОВАТЬ СПИСОК, А КОГДА КОРТЕЖ?")
print(rasdelitel)

print("""
СПИСОК (list):
  ✅ Когда данные могут изменяться
  ✅ Для коллекций однородных данных
  ✅ Когда нужны методы изменения (append, remove, sort, и т.д.)
  
  Примеры:
  - Список покупок
  - Результаты поиска
  - Список пользователей

КОРТЕЖ (tuple):
  ✅ Когда данные не должны изменяться
  ✅ Для группировки разнородных данных
  ✅ Для возврата нескольких значений из функции
  ✅ Как ключи словаря (списки нельзя!)
  ✅ Быстрее и использует меньше памяти
  
  Примеры:
  - Координаты точки (x, y)
  - RGB цвет (255, 128, 0)
  - Дата (год, месяц, день)
  - Запись в базе данных (id, name, email)
""")

print("\n" + rasdelitel)
print("ПРЕОБРАЗОВАНИЕ МЕЖДУ СПИСКОМ И КОРТЕЖЕМ")
print(rasdelitel)

# Список → Кортеж
my_list = [1, 2, 3, 4, 5]
my_tuple = tuple(my_list)
print(f"Список: {my_list}")
print(f"Кортеж: {my_tuple}")

# Кортеж → Список
numbers_tuple = (10, 20, 30)
numbers_list = list(numbers_tuple)
print(f"\nКортеж: {numbers_tuple}")
print(f"Список: {numbers_list}")

print("\n" + rasdelitel)
print("СРАВНЕНИЕ ПРОИЗВОДИТЕЛЬНОСТИ")
print(rasdelitel)

import sys

my_list = [1, 2, 3, 4, 5]
my_tuple = (1, 2, 3, 4, 5)

print(f"Размер списка в памяти: {sys.getsizeof(my_list)} байт")
print(f"Размер кортежа в памяти: {sys.getsizeof(my_tuple)} байт")
print("\nКортежи занимают меньше памяти и работают быстрее!")

print("\n" + rasdelitel)
print("ИТОГИ")
print(rasdelitel)
print("""
СПИСОК (LIST) - изменяемая последовательность:
  Создание: [1, 2, 3] или list()
  Методы: append(), insert(), remove(), pop(), clear(), sort(), reverse()
  Доступ: list[index], list[start:end]
  
КОРТЕЖ (TUPLE) - неизменяемая последовательность:
  Создание: (1, 2, 3) или tuple()
  Методы: count(), index()
  Доступ: tuple[index], tuple[start:end]
  Особенности: неизменяемый, быстрее, может быть ключом словаря

ОБЩИЕ ОПЕРАЦИИ:
  +      - конкатенация
  *      - повторение
  in     - проверка наличия
  len()  - длина
  min(), max(), sum()  - агрегация (для чисел)
""")
