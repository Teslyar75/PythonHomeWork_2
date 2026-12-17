"""
СИНТАКСИЧЕСКИЙ САХАР В PYTHON
==============================

Синтаксический сахар (Syntactic Sugar) — это синтаксические возможности языка 
программирования, которые не добавляют новой функциональности, но делают код 
более кратким, читаемым или выразительным.

Все примеры синтаксического сахара можно заменить более многословными конструкциями,
но сахар делает код элегантнее и понятнее.

Автор: Учебный материал по Python
Дата: 2026-01-18
"""

rasdelitel = "─" * 50
print(rasdelitel)
print("СИНТАКСИЧЕСКИЙ САХАР В PYTHON")
print(rasdelitel)
print()


# ============================================================================
# 1. ТЕРНАРНЫЙ ОПЕРАТОР (Conditional Expression)
# ============================================================================

print(rasdelitel)
print("1. ТЕРНАРНЫЙ ОПЕРАТОР")
print(rasdelitel)
print("Появился в Python 2.5 (2006 год)")
print()

# С синтаксическим сахаром
age = 20
status = "Взрослый" if age >= 18 else "Ребенок"
print(f"С сахаром: {status}")

# БЕЗ синтаксического сахара
age = 20
if age >= 18:
    status = "Взрослый"
else:
    status = "Ребенок"
print(f"Без сахара: {status}")

print()


# ============================================================================
# 2. СПИСКОВЫЕ ВКЛЮЧЕНИЯ (List Comprehension)
# ============================================================================

print(rasdelitel)
print("2. СПИСКОВЫЕ ВКЛЮЧЕНИЯ (List Comprehension)")
print(rasdelitel)
print("Появились в Python 2.0 (2000 год)")
print()

# С синтаксическим сахаром
squares = [x**2 for x in range(10)]
print(f"С сахаром: {squares}")

# БЕЗ синтаксического сахара
squares = []
for x in range(10):
    squares.append(x**2)
print(f"Без сахара: {squares}")

# Со условием
even_squares = [x**2 for x in range(10) if x % 2 == 0]
print(f"\nС условием (сахар): {even_squares}")

# БЕЗ сахара
even_squares = []
for x in range(10):
    if x % 2 == 0:
        even_squares.append(x**2)
print(f"С условием (без сахара): {even_squares}")

print()


# ============================================================================
# 3. СЛОВАРНЫЕ ВКЛЮЧЕНИЯ (Dict Comprehension)
# ============================================================================

print(rasdelitel)
print("3. СЛОВАРНЫЕ ВКЛЮЧЕНИЯ (Dict Comprehension)")
print(rasdelitel)
print("Появились в Python 2.7 и 3.0 (2010 год)")
print()

# С синтаксическим сахаром
numbers = [1, 2, 3, 4, 5]
squares_dict = {x: x**2 for x in numbers}
print(f"С сахаром: {squares_dict}")

# БЕЗ синтаксического сахара
squares_dict = {}
for x in numbers:
    squares_dict[x] = x**2
print(f"Без сахара: {squares_dict}")

# Переворот словаря
original = {"a": 1, "b": 2, "c": 3}
reversed_dict = {v: k for k, v in original.items()}
print(f"\nПереворот (сахар): {reversed_dict}")

# БЕЗ сахара
reversed_dict = {}
for k, v in original.items():
    reversed_dict[v] = k
print(f"Переворот (без сахара): {reversed_dict}")

print()


# ============================================================================
# 4. МНОЖЕСТВЕННЫЕ ВКЛЮЧЕНИЯ (Set Comprehension)
# ============================================================================

print(rasdelitel)
print("4. МНОЖЕСТВЕННЫЕ ВКЛЮЧЕНИЯ (Set Comprehension)")
print(rasdelitel)
print("Появились в Python 2.7 и 3.0 (2010 год)")
print()

# С синтаксическим сахаром
numbers = [1, 2, 2, 3, 3, 3, 4, 4, 5]
unique_squares = {x**2 for x in numbers}
print(f"С сахаром: {unique_squares}")

# БЕЗ синтаксического сахара
unique_squares = set()
for x in numbers:
    unique_squares.add(x**2)
print(f"Без сахара: {unique_squares}")

print()


# ============================================================================
# 5. ГЕНЕРАТОРНЫЕ ВЫРАЖЕНИЯ (Generator Expression)
# ============================================================================

print(rasdelitel)
print("5. ГЕНЕРАТОРНЫЕ ВЫРАЖЕНИЯ (Generator Expression)")
print(rasdelitel)
print("Появились в Python 2.4 (2004 год)")
print()

# С синтаксическим сахаром (ленивое вычисление)
gen = (x**2 for x in range(5))
print(f"С сахаром (генератор): {gen}")
print(f"Значения: {list(gen)}")

# БЕЗ синтаксического сахара
def squares_generator():
    for x in range(5):
        yield x**2

gen = squares_generator()
print(f"Без сахара (функция): {gen}")
print(f"Значения: {list(gen)}")

print()


# ============================================================================
# 6. F-СТРОКИ (f-strings, Formatted String Literals)
# ============================================================================

print(rasdelitel)
print("6. F-СТРОКИ (f-strings)")
print(rasdelitel)
print("Появились в Python 3.6 (2016 год)")
print()

name = "Иван"
age = 25
pi = 3.14159265

# С синтаксическим сахаром
text1 = f"Привет, {name}! Тебе {age} лет."
text2 = f"Число π ≈ {pi:.2f}"
text3 = f"2 + 2 = {2 + 2}"
print(f"С сахаром:")
print(f"  {text1}")
print(f"  {text2}")
print(f"  {text3}")

# БЕЗ синтаксического сахара (старые методы)
text1 = "Привет, {}! Тебе {} лет.".format(name, age)
text2 = "Число π ≈ {:.2f}".format(pi)
text3 = "2 + 2 = {}".format(2 + 2)
print(f"\nБез сахара (.format):")
print(f"  {text1}")
print(f"  {text2}")
print(f"  {text3}")

# Совсем старый способ
text1 = "Привет, %s! Тебе %d лет." % (name, age)
print(f"\nСовсем без сахара (%): {text1}")

print()


# ============================================================================
# 7. РАСПАКОВКА (Unpacking)
# ============================================================================

print(rasdelitel)
print("7. РАСПАКОВКА (Unpacking)")
print(rasdelitel)
print()

# С синтаксическим сахаром
a, b = 1, 2
print(f"С сахаром: a={a}, b={b}")

# БЕЗ синтаксического сахара
temp = (1, 2)
a = temp[0]
b = temp[1]
print(f"Без сахара: a={a}, b={b}")

# Обмен значений
a, b = 5, 10
print(f"\nДо обмена: a={a}, b={b}")

# С сахаром (одна строка!)
a, b = b, a
print(f"После обмена (сахар): a={a}, b={b}")

# БЕЗ сахара
a, b = 5, 10
temp = a
a = b
b = temp
print(f"После обмена (без сахара): a={a}, b={b}")

# Расширенная распаковка (Python 3+)
first, *middle, last = [1, 2, 3, 4, 5]
print(f"\nРасширенная распаковка: first={first}, middle={middle}, last={last}")

print()


# ============================================================================
# 8. МНОЖЕСТВЕННОЕ СРАВНЕНИЕ (Chained Comparison)
# ============================================================================

print(rasdelitel)
print("8. МНОЖЕСТВЕННОЕ СРАВНЕНИЕ (Chained Comparison)")
print(rasdelitel)
print()

x = 15

# С синтаксическим сахаром
if 10 < x < 20:
    result = "x между 10 и 20"
print(f"С сахаром: {result}")

# БЕЗ синтаксического сахара
if x > 10 and x < 20:
    result = "x между 10 и 20"
print(f"Без сахара: {result}")

# Сложные цепочки
a, b, c = 5, 10, 15
if a < b < c:
    print(f"\nЦепочка (сахар): {a} < {b} < {c} ✓")

if a < b and b < c:
    print(f"Цепочка (без сахара): {a} < {b} < {c} ✓")

print()


# ============================================================================
# 9. МНОЖЕСТВЕННОЕ ПРИСВАИВАНИЕ
# ============================================================================

print(rasdelitel)
print("9. МНОЖЕСТВЕННОЕ ПРИСВАИВАНИЕ")
print(rasdelitel)
print()

# С синтаксическим сахаром
x = y = z = 0
print(f"С сахаром: x={x}, y={y}, z={z}")

# БЕЗ синтаксического сахара
x = 0
y = 0
z = 0
print(f"Без сахара: x={x}, y={y}, z={z}")

# Множественное присваивание разных значений
a, b, c = 1, 2, 3
print(f"\nРазные значения (сахар): a={a}, b={b}, c={c}")

print()


# ============================================================================
# 10. ОПЕРАТОР МОРЖА (Walrus Operator :=)
# ============================================================================

print(rasdelitel)
print("10. ОПЕРАТОР МОРЖА (Walrus Operator :=)")
print(rasdelitel)
print("Появился в Python 3.8 (2019 год)")
print()

# С синтаксическим сахаром
numbers = [1, 2, 3, 4, 5]
if (n := len(numbers)) > 3:
    print(f"С сахаром: Список длинный, содержит {n} элементов")

# БЕЗ синтаксического сахара
numbers = [1, 2, 3, 4, 5]
n = len(numbers)
if n > 3:
    print(f"Без сахара: Список длинный, содержит {n} элементов")

# В цикле while
print("\nПример с вводом данных:")
# С сахаром (в реальности с input)
data = ["hello", "world", "quit"]
index = 0
while (line := data[index] if index < len(data) else "quit") != "quit":
    print(f"  Обработка: {line}")
    index += 1

print()


# ============================================================================
# 11. ОПЕРАТОРЫ ЧЛЕНСТВА (in, not in)
# ============================================================================

print(rasdelitel)
print("11. ОПЕРАТОРЫ ЧЛЕНСТВА (in, not in)")
print(rasdelitel)
print()

numbers = [1, 2, 3, 4, 5]

# С синтаксическим сахаром
if 3 in numbers:
    print(f"С сахаром: 3 найдено в списке")

# БЕЗ синтаксического сахара
found = False
for num in numbers:
    if num == 3:
        found = True
        break
if found:
    print(f"Без сахара: 3 найдено в списке")

# not in
if 10 not in numbers:
    print(f"\nС сахаром (not in): 10 не найдено")

# БЕЗ сахара
found = False
for num in numbers:
    if num == 10:
        found = True
        break
if not found:
    print(f"Без сахара (not in): 10 не найдено")

print()


# ============================================================================
# 12. ОПЕРАТОР IS (Identity Comparison)
# ============================================================================

print(rasdelitel)
print("12. ОПЕРАТОР IS (проверка идентичности)")
print(rasdelitel)
print()

a = None
b = None

# С синтаксическим сахаром
if a is None:
    print(f"С сахаром: a является None")

# БЕЗ синтаксического сахара (используя id())
if id(a) == id(None):
    print(f"Без сахара: a является None")

# Проверка на один объект
x = [1, 2, 3]
y = x
if x is y:
    print(f"\nС сахаром: x и y — один объект")

if id(x) == id(y):
    print(f"Без сахара: x и y — один объект")

print()


# ============================================================================
# 13. ДЕКОРАТОРЫ (Decorators)
# ============================================================================

print(rasdelitel)
print("13. ДЕКОРАТОРЫ (Decorators)")
print(rasdelitel)
print("Появились в Python 2.4 (2004 год)")
print()

# Определяем декоратор
def my_decorator(func):
    def wrapper():
        print("  До вызова функции")
        func()
        print("  После вызова функции")
    return wrapper

# С синтаксическим сахаром
@my_decorator
def say_hello():
    print("  Привет!")

print("С сахаром (@decorator):")
say_hello()

# БЕЗ синтаксического сахара
def say_goodbye():
    print("  Пока!")

say_goodbye = my_decorator(say_goodbye)

print("\nБез сахара (ручное применение):")
say_goodbye()

print()


# ============================================================================
# 14. КОНТЕКСТНЫЕ МЕНЕДЖЕРЫ (with statement)
# ============================================================================

print(rasdelitel)
print("14. КОНТЕКСТНЫЕ МЕНЕДЖЕРЫ (with statement)")
print(rasdelitel)
print("Появились в Python 2.5 (2006 год)")
print()

# С синтаксическим сахаром
print("С сахаром (with):")
with open("test_file.txt", "w", encoding="utf-8") as f:
    f.write("Тестовые данные")
    print("  Файл открыт и записан")
print("  Файл автоматически закрыт")

# БЕЗ синтаксического сахара
print("\nБез сахара (try-finally):")
f = open("test_file.txt", "w", encoding="utf-8")
try:
    f.write("Тестовые данные")
    print("  Файл открыт и записан")
finally:
    f.close()
    print("  Файл вручную закрыт")

print()


# ============================================================================
# 15. ОПЕРАТОРЫ РАСШИРЕННОГО ПРИСВАИВАНИЯ (+=, -=, *=, и т.д.)
# ============================================================================

print(rasdelitel)
print("15. ОПЕРАТОРЫ РАСШИРЕННОГО ПРИСВАИВАНИЯ")
print(rasdelitel)
print()

# С синтаксическим сахаром
x = 10
x += 5  # x = x + 5
print(f"С сахаром (+=): x = {x}")

# БЕЗ синтаксического сахара
x = 10
x = x + 5
print(f"Без сахара: x = {x}")

# Для списков
lst = [1, 2, 3]
lst += [4, 5]
print(f"\nСписок с += (сахар): {lst}")

lst = [1, 2, 3]
lst = lst + [4, 5]
print(f"Список без сахара: {lst}")

print()


# ============================================================================
# 16. LAMBDA-ФУНКЦИИ
# ============================================================================

print(rasdelitel)
print("16. LAMBDA-ФУНКЦИИ (Анонимные функции)")
print(rasdelitel)
print()

# С синтаксическим сахаром
square = lambda x: x**2
print(f"С сахаром (lambda): square(5) = {square(5)}")

# БЕЗ синтаксического сахара
def square(x):
    return x**2
print(f"Без сахара (def): square(5) = {square(5)}")

# В sorted
numbers = [5, 2, 8, 1, 9]
sorted_nums = sorted(numbers, key=lambda x: -x)
print(f"\nСортировка с lambda: {sorted_nums}")

# БЕЗ lambda
def reverse_key(x):
    return -x
sorted_nums = sorted(numbers, key=reverse_key)
print(f"Сортировка без lambda: {sorted_nums}")

print()


# ============================================================================
# 17. СРЕЗЫ (Slicing)
# ============================================================================

print(rasdelitel)
print("17. СРЕЗЫ (Slicing)")
print(rasdelitel)
print()

numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

# С синтаксическим сахаром
first_five = numbers[:5]
print(f"С сахаром (срез): {first_five}")

# БЕЗ синтаксического сахара
first_five = []
for i in range(5):
    first_five.append(numbers[i])
print(f"Без сахара: {first_five}")

# Реверс списка
reversed_list = numbers[::-1]
print(f"\nРеверс с сахаром: {reversed_list}")

# БЕЗ сахара
reversed_list = []
for i in range(len(numbers) - 1, -1, -1):
    reversed_list.append(numbers[i])
print(f"Реверс без сахара: {reversed_list}")

print()


# ============================================================================
# 18. АРГУМЕНТЫ *args и **kwargs
# ============================================================================

print(rasdelitel)
print("18. ПЕРЕМЕННОЕ КОЛИЧЕСТВО АРГУМЕНТОВ (*args, **kwargs)")
print(rasdelitel)
print()

# С синтаксическим сахаром
def sum_all(*args):
    return sum(args)

result = sum_all(1, 2, 3, 4, 5)
print(f"С сахаром (*args): sum_all(1,2,3,4,5) = {result}")

# БЕЗ синтаксического сахара (принимаем список явно)
def sum_all_list(numbers_list):
    return sum(numbers_list)

result = sum_all_list([1, 2, 3, 4, 5])
print(f"Без сахара (список): sum_all_list([1,2,3,4,5]) = {result}")

# **kwargs
def print_info(**kwargs):
    for key, value in kwargs.items():
        print(f"  {key}: {value}")

print("\nС сахаром (**kwargs):")
print_info(name="Иван", age=25, city="Москва")

print()


# ============================================================================
# 19. ENUMERATE
# ============================================================================

print(rasdelitel)
print("19. ENUMERATE (индексация в цикле)")
print(rasdelitel)
print()

fruits = ["яблоко", "банан", "груша"]

# С синтаксическим сахаром
print("С сахаром (enumerate):")
for index, fruit in enumerate(fruits):
    print(f"  {index}: {fruit}")

# БЕЗ синтаксического сахара
print("\nБез сахара (ручной счетчик):")
index = 0
for fruit in fruits:
    print(f"  {index}: {fruit}")
    index += 1

print()


# ============================================================================
# 20. ZIP
# ============================================================================

print(rasdelitel)
print("20. ZIP (объединение итерируемых объектов)")
print(rasdelitel)
print()

names = ["Анна", "Иван", "Мария"]
ages = [25, 30, 22]

# С синтаксическим сахаром
print("С сахаром (zip):")
for name, age in zip(names, ages):
    print(f"  {name}: {age} лет")

# БЕЗ синтаксического сахара
print("\nБез сахара (индексация):")
for i in range(len(names)):
    print(f"  {names[i]}: {ages[i]} лет")

print()


# ============================================================================
# ИТОГИ: ЗАЧЕМ НУЖЕН СИНТАКСИЧЕСКИЙ САХАР?
# ============================================================================

print(rasdelitel)
print("ИТОГИ: ЗАЧЕМ НУЖЕН СИНТАКСИЧЕСКИЙ САХАР?")
print(rasdelitel)
print()

print("""
ПРЕИМУЩЕСТВА СИНТАКСИЧЕСКОГО САХАРА:

✓ ЧИТАЕМОСТЬ
  Код легче понять с первого взгляда
  
✓ КРАТКОСТЬ
  Меньше строк кода = меньше ошибок
  
✓ ВЫРАЗИТЕЛЬНОСТЬ
  Код яснее выражает намерения программиста
  
✓ ПРОИЗВОДИТЕЛЬНОСТЬ
  Иногда оптимизированнее (list comprehension vs цикл)
  
✓ PYTHONIC КОД
  Следование идиомам языка

НЕДОСТАТКИ:

✗ ОБУЧЕНИЕ
  Нужно время, чтобы привыкнуть к новому синтаксису
  
✗ ЗЛОУПОТРЕБЛЕНИЕ
  Можно сделать код нечитаемым (вложенные comprehensions)

ФИЛОСОФИЯ PYTHON (The Zen of Python):
  "Beautiful is better than ugly"
  "Simple is better than complex"
  "Readability counts"

ВЫВОД: Синтаксический сахар делает Python одним из самых читаемых языков!
""")

print(rasdelitel)
print("КОНЕЦ ПРИМЕРОВ")
print(rasdelitel)

# Удаляем тестовый файл
import os
if os.path.exists("test_file.txt"):
    os.remove("test_file.txt")
    print("\n[Тестовый файл удален]")
