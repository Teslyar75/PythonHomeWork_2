# Методы строк (str) в Python
# Полное описание с примерами и комментариями
# Строка — неизменяемая (immutable) последовательность символов.

s = "Hello World"
print(dir(s))

# ============================================================
# ИЗМЕНЕНИЕ РЕГИСТРА
# ============================================================

# lower() — все символы в нижний регистр
print("HELLO".lower())  # "hello"

# upper() — все символы в верхний регистр
print("hello".upper())  # "HELLO"

# capitalize() — первая буква заглавная, остальные строчные
print("hello world".capitalize())  # "Hello world"

# title() — первая буква каждого слова заглавная
print("hello world".title())  # "Hello World"

# swapcase() — инверсия регистра (верхний <-> нижний)
print("Hello".swapcase())  # "hELLO"

# casefold() — агрессивное понижение (для сравнения, учитывает Unicode)
print("straße".casefold())  # "strasse"
print("HELLO".casefold())   # "hello"

# ============================================================
# ОБЪЕДИНЕНИЕ СТРОК (join)
# ============================================================
# Синтаксис: separator.join(iterable)
# separator — строка-разделитель (вызывается НА ней: " ".join(...))
# iterable — итерируемый объект, все элементы должны быть строками
# Результат: строка из элементов iterable, разделённых separator

# Пустая строка как разделитель — простая конкатенация
print("".join(["a", "b", "c"]))  # "abc"

# Пробел — слова через пробел
print(" ".join(["Hello", "World"]))  # "Hello World"

# Запятая с пробелом
print(", ".join(["apple", "banana", "cherry"]))  # "apple, banana, cherry"

# Перенос строки — объединение строк в многострочный текст
lines = ["Line 1", "Line 2", "Line 3"]
print("\n".join(lines))

# Дефис, слеш и т.д.
print("-".join(["2024", "01", "15"]))  # "2024-01-15"

# Список чисел — сначала преобразовать в строки
nums = [1, 2, 3]
print(", ".join(str(x) for x in nums))  # "1, 2, 3"

# Один элемент — разделитель не появляется между символами
print("-".join(["one"]))  # "one"

# ============================================================
# РАЗДЕЛЕНИЕ СТРОК (split, splitlines)
# ============================================================

# split(sep=None, maxsplit=-1) — разделить по sep (по умолчанию — по пробелам)
print("a b c".split())           # ['a', 'b', 'c']
print("a,b,c".split(","))        # ['a', 'b', 'c']
print("a::b::c".split("::"))     # ['a', 'b', 'c']
print("a b c".split(maxsplit=1)) # ['a', 'b c'] — только одно разбиение

# rsplit(sep=None, maxsplit=-1) — разбиение справа налево
print("a b c d".rsplit(maxsplit=2))  # ['a b', 'c', 'd']

# splitlines(keepends=False) — разделить по переводам строк
print("Line1\nLine2\nLine3".splitlines())  # ['Line1', 'Line2', 'Line3']
print("Line1\nLine2".splitlines(keepends=True))  # ['Line1\n', 'Line2']

# ============================================================
# ПОИСК И ПОДСЧЁТ
# ============================================================

# find(sub[, start[, end]]) — индекс первого вхождения, -1 если нет
print("hello".find("l"))    # 2
print("hello".find("x"))    # -1
print("hello".find("l", 3)) # 3 — поиск с индекса 3

# rfind(sub[, start[, end]]) — индекс последнего вхождения
print("hello".rfind("l"))   # 3

# index(sub[, start[, end]]) — как find, но ValueError если нет
print("hello".index("e"))   # 1
# print("hello".index("x")) # ValueError

# rindex(sub[, start[, end]]) — индекс последнего вхождения, ValueError если нет
print("hello".rindex("l"))  # 3

# count(sub[, start[, end]]) — количество вхождений подстроки
print("hello".count("l"))     # 2
print("Mississippi".count("ss"))  # 2

# ============================================================
# ПРОВЕРКИ НАЧАЛА И КОНЦА
# ============================================================

# startswith(prefix[, start[, end]]) — начинается с prefix?
print("hello".startswith("he"))   # True
print("hello".startswith("HE"))   # False
print("hello".startswith(("he", "ho")))  # True — tuple префиксов

# endswith(suffix[, start[, end]]) — заканчивается на suffix?
print("hello".endswith("lo"))    # True
print("file.txt".endswith(".txt"))  # True

# removeprefix(prefix) — убрать префикс, если есть (Python 3.9+)
print("hello".removeprefix("he"))  # "llo"

# removesuffix(suffix) — убрать суффикс, если есть (Python 3.9+)
print("file.txt".removesuffix(".txt"))  # "file"

# ============================================================
# ЗАМЕНА
# ============================================================

# replace(old, new[, count]) — заменить old на new (count раз, по умолчанию — все)
print("hello".replace("l", "L"))     # "heLLo"
print("hello".replace("l", "L", 1)) # "heLlo" — только первое

# expandtabs(tabsize=8) — заменить табуляцию пробелами
print("a\tb".expandtabs(4))  # "a   b"

# ============================================================
# УДАЛЕНИЕ ПРОБЕЛОВ (strip)
# ============================================================

# strip([chars]) — убрать символы chars с обоих концов (по умолчанию — пробелы, \n, \t)
print("  hello  ".strip())   # "hello"
print("***hello***".strip("*"))  # "hello"

# lstrip([chars]) — убрать слева
print("  hello  ".lstrip())  # "hello  "

# rstrip([chars]) — убрать справа
print("  hello  ".rstrip())  # "  hello"

# ============================================================
# ВЫРАВНИВАНИЕ И ЗАПОЛНЕНИЕ
# ============================================================

# center(width[, fillchar]) — выровнять по центру, заполнить fillchar
print("Hi".center(10, "*"))  # "****Hi****"

# ljust(width[, fillchar]) — по левому краю
print("Hi".ljust(8, "-"))  # "Hi------"

# rjust(width[, fillchar]) — по правому краю
print("42".rjust(5, "0"))  # "00042"

# zfill(width) — заполнить нулями слева
print("42".zfill(5))   # "00042"
print("-42".zfill(5))  # "-0042" — знак сохраняется

# ============================================================
# ПРОВЕРКИ ТИПА СИМВОЛОВ
# ============================================================

# isalpha() — все символы — буквы
print("Hello".isalpha())  # True
print("Hello1".isalpha()) # False

# isdigit() / isdecimal() / isnumeric() — цифры
print("123".isdigit())   # True
print("½".isnumeric())   # True (дробь)
print("123".isdecimal()) # True

# isalnum() — буквы или цифры
print("Hello123".isalnum())  # True

# isspace() — только пробельные символы
print("   ".isspace())   # True

# islower() / isupper() / istitle()
print("hello".islower())  # True
print("HELLO".isupper())  # True
print("Hello World".istitle())  # True

# isascii() — все символы ASCII
print("Hello".isascii())  # True
print("Привет".isascii()) # False

# isprintable() — все символы печатаемые
print("hello".isprintable())  # True
print("hello\n".isprintable())  # False

# isidentifier() — подходит как имя переменной
print("var_name".isidentifier())  # True
print("123var".isidentifier())    # False

# ============================================================
# ФОРМАТИРОВАНИЕ
# ============================================================

# format(*args, **kwargs) — форматирование через {}
print("{} + {} = {}".format(1, 2, 3))  # "1 + 2 = 3"
print("{name}: {age}".format(name="Anna", age=25))  # "Anna: 25"

# format_map(mapping) — форматирование из словаря
print("{a} {b}".format_map({"a": 1, "b": 2}))  # "1 2"

# ============================================================
# КОДИРОВКА
# ============================================================

# encode(encoding='utf-8', errors='strict') — строка в байты
print("hello".encode())  # b'hello'
print("Привет".encode("utf-8"))  # b'\xd0\x9f\xd1\x80\xd0\xb8\xd0\xb2\xe2\x80\xa6'

# partition(sep) / rpartition(sep) — разбить на 3 части: до sep, sep, после sep
print("hello-world".partition("-"))  # ('hello', '-', 'world')
print("a.b.c".partition("."))       # ('a', '.', 'b.c')
print("hello-world".rpartition("-")) # ('hello', '-', 'world')

# ============================================================
# ПРОВЕРКА ВХОЖДЕНИЯ
# ============================================================

# in / not in — подстрока в строке
print("ell" in "hello")  # True
print("xyz" not in "hello")  # True

# ============================================================
# ПРАКТИЧЕСКИЕ ПРИМЕРЫ
# ============================================================

# Строка → split в переменные → конкатенация переменных через +
s = "Hello World"
first, second = s.split()  # first="Hello", second="World"
result = first + " " + second
print(result)  # "Hello World"

# Переменные с преобразованием при объединении
result = first.upper() + "-" + second.lower()
print(result)  # "HELLO-world"

# Распаковка по разделителю (например, Фамилия Имя)
full_name = "Иванов Иван"
surname, name = full_name.split()
greeting = "Привет, " + name + " " + surname + "!"
print(greeting)  # "Привет, Иван Иванов!"

# Дата в формате "год-месяц-день" → переменные → свой формат
date_str = "2024-01-15"
year, month, day = date_str.split("-")
formatted = day + "." + month + "." + year
print(formatted)  # "15.01.2024"

# Или через join
formatted = ".".join([day, month, year])

# CSV-строка из списка
headers = ["name", "age", "city"]
print(",".join(headers))  # "name,age,city"

# Путь к файлу
parts = ["home", "user", "file.txt"]
path = "/".join(parts)  # "home/user/file.txt"

# Многострочный текст из списка строк
paragraph = "\n\n".join(["First para.", "Second para."])

# Нормализация: привести к нижнему регистру и убрать пробелы
user_input = "  HELlo  "
normalized = user_input.strip().lower()

# Проверка расширения файла
filename = "document.pdf"
is_pdf = filename.lower().endswith(".pdf")

# Конкатенация через f-строку (рекомендуется вместо +)
name_var = "Anna"
age_var = 25
msg = f"{name_var} is {age_var} years old"
print(msg)  # "Anna is 25 years old"

# Цепочка методов: split → переменные → join с разделителем
tags = "python, tutorial, beginner"
tag_list = tags.split(", ")
clean_tags = ", ".join(t.strip() for t in tag_list)
