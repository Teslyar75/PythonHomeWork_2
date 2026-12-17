# Операции с простыми типами данных в Python
# int, float, str, bool
rasdelitel = "─" * 50
print(rasdelitel)
print("АРИФМЕТИЧЕСКИЕ ОПЕРАЦИИ С ЧИСЛАМИ")
print(rasdelitel)

# Целые числа (int)
a = 10
b = 3

print(f"a = {a}, b = {b}")
print(rasdelitel)

# Сложение
result = a + b
print(f"Сложение: {a} + {b} = {result}")

# Вычитание
result = a - b
print(f"Вычитание: {a} - {b} = {result}")

# Умножение
result = a * b
print(f"Умножение: {a} * {b} = {result}")

# Деление (всегда возвращает float)
result = a / b
print(f"Деление: {a} / {b} = {result}")
print(f"Тип результата: {type(result)}")
# В Python: 10 / 3 = 3.333... (всегда float)
# В C, C++: 10 / 3 = 3 (целочисленное деление для int)
# В C#, Go: 10 / 3 = 3 (целочисленное деление для int)
# В JavaScript: 10 / 3 = 3.333... (всегда число с плавающей точкой)
# Python явно разделяет обычное деление (/) и целочисленное (//)

# Целочисленное деление (floor division)
result = a // b
print(f"Целочисленное деление: {a} // {b} = {result}")
print(f"Тип результата: {type(result)}")
# В Python: 10 // 3 = 3 (явное целочисленное деление)
# В C, C++, C#, Go: 10 / 3 = 3 (для int автоматически целочисленное)
# В JavaScript: Math.floor(10 / 3) = 3 (нужна явная функция)
# Python имеет отдельный оператор // для ясности намерений

# Остаток от деления (модуль)
result = a % b
print(f"Остаток от деления: {a} % {b} = {result}")
print(f"Тип результата: {type(result)}")

# Возведение в степень
result = a ** b
print(f"Возведение в степень: {a} ** {b} = {result}")
print(f"Тип результата: {type(result)}")
# В Python: 10 ** 3 = 1000 (оператор **)
# В C, C++: pow(10, 3) = 1000.0 (функция из math.h, возвращает double)
# В C#: Math.Pow(10, 3) = 1000.0 (метод класса Math)
# В Go: math.Pow(10, 3) = 1000.0 (функция из пакета math)
# В JavaScript: 10 ** 3 = 1000 или Math.pow(10, 3) = 1000
# Python имеет встроенный оператор **, что удобнее функций

print("\n" + rasdelitel)
print("ОПЕРАЦИИ С ЧИСЛАМИ С ПЛАВАЮЩЕЙ ТОЧКОЙ (FLOAT)")
print(rasdelitel)

x = 10.5
y = 2.5

print(f"x = {x}, y = {y}")
print(rasdelitel)

print(f"Сложение: {x} + {y} = {x + y}")
print(f"Вычитание: {x} - {y} = {x - y}")
print(f"Умножение: {x} * {y} = {x * y}")
print(f"Деление: {x} / {y} = {x / y}")
print(f"Возведение в степень: {x} ** {y} = {x ** y}")
print(f"Тип результата: {type(x ** y)}")

# Округление
print(f"\nОкругление {x} до целого: {round(x)}")
print(f"Округление {x} до 1 знака: {round(x, 1)}")

# Модуль числа (абсолютное значение)
negative = -15.7
print(f"Модуль {negative}: {abs(negative)}") # модуль числа -15.7 это 15.7

print("\n" + rasdelitel)
print("ОПЕРАЦИИ СРАВНЕНИЯ")
print(rasdelitel)

a = 10
b = 20
c = 10

print(f"a = {a}, b = {b}, c = {c}")
print(rasdelitel)

# Равенство
print(f"{a} == {b}: {a == b}")  # False
print(f"{a} == {c}: {a == c}")  # True

# Неравенство
print(f"{a} != {b}: {a != b}")  # True
print(f"{a} != {c}: {a != c}")  # False

# Больше
print(f"{a} > {b}: {a > b}")    # False
print(f"{b} > {a}: {b > a}")    # True

# Меньше
print(f"{a} < {b}: {a < b}")    # True

# Больше или равно
print(f"{a} >= {c}: {a >= c}")  # True

# Меньше или равно
print(f"{a} <= {b}: {a <= b}")  # True

# Цепочка сравнений (особенность Python!)
print(f"\n{a} < {b} < 30: {a < b < 30}")  # True
print(f"5 < {a} < 15: {5 < a < 15}")      # True
# В Python: можно писать 5 < x < 15 (цепочка сравнений)
# В C, C++, C#, Go: нужно писать x > 5 && x < 15 (логическое И)
# В JavaScript: нужно писать x > 5 && x < 15 (логическое И)
# Python позволяет более читаемый синтаксис для диапазонов

print("\n" + rasdelitel)
print("ЛОГИЧЕСКИЕ ОПЕРАЦИИ (BOOL)")
print(rasdelitel)

is_adult = True
has_license = False
is_student = True

print(f"is_adult = {is_adult}")
print(f"has_license = {has_license}")
print(f"is_student = {is_student}")
print(rasdelitel)

# Логическое И (and) - все условия должны быть True
result = is_adult and has_license
print(f"is_adult AND has_license: {result}")  # False

result = is_adult and is_student
print(f"is_adult AND is_student: {result}")   # True

# Логическое ИЛИ (or) - хотя бы одно условие True
result = is_adult or has_license
print(f"is_adult OR has_license: {result}")   # True

result = has_license or False
print(f"has_license OR False: {result}")      # False

# Логическое НЕ (not) - инверсия
result = not is_adult
print(f"NOT is_adult: {result}")              # False

result = not has_license
print(f"NOT has_license: {result}")           # True

# Комбинирование операций
age = 25
has_car = True
result = (age >= 18) and has_car
print(f"\nВозраст >= 18 И есть машина: {result}")

# Приоритет операций: not > and > or
result = True or False and False
print(f"True OR False AND False = {result}")  # True (сначала and, потом or)

result = (True or False) and False
print(f"(True OR False) AND False = {result}")  # False (скобки меняют порядок)

print("\n" + rasdelitel)
print("ОПЕРАЦИИ СО СТРОКАМИ (STR)")
print(rasdelitel)

str1 = "Python"
str2 = "Programming"
str3 = "python"

print(f'str1 = "{str1}"')
print(f'str2 = "{str2}"')
print(f'str3 = "{str3}"')
print(rasdelitel)

# Конкатенация (сложение строк)
result = str1 + " " + str2
print(f'Конкатенация: {str1} + {str2} = {result}')
# В Python: "Hello" + " " + "World" = "Hello World" (оператор +)
# В C: strcat(str1, str2) (функция, нужно управление памятью)
# В C++: str1 + str2 (перегрузка оператора для std::string)
# В C#: str1 + str2 или string.Concat(str1, str2)
# В Go: str1 + str2 (оператор + для строк)
# В JavaScript: str1 + str2 (оператор + для строк)
# Python, C++, C#, Go, JS имеют похожий синтаксис для конкатенации

# Повторение строки
result = str1 * 3
print(f'Повторение: {str1} * 3 = {result}')
# В Python: "Hi" * 3 = "HiHiHi" (оператор * для строк)
# В C, C++: нет встроенного оператора, нужен цикл или функция
# В C#: string.Concat(Enumerable.Repeat("Hi", 3)) (LINQ)
# В Go: strings.Repeat("Hi", 3) (функция из пакета strings)
# В JavaScript: "Hi".repeat(3) (метод repeat)
# Python имеет встроенный оператор *, что очень удобно

# Длина строки
length = len(str1)
print(f'Длина строки {str1}: {length}')

# Доступ к символам по индексу (индексация начинается с 0)
first_char = str1[0]
last_char = str1[-1]  # -1 означает последний символ
print(f'Первый символ {str1}: {first_char}')
print(f'Последний символ {str1}: {last_char}')
# В Python: str[-1] - последний символ (отрицательные индексы)
# В C, C++: str[strlen(str)-1] (нужно вычислять длину)
# В C#: str[str.Length - 1] (нужно вычислять длину)
# В Go: str[len(str)-1] (нужно вычислять длину)
# В JavaScript: str[str.length - 1] (нужно вычислять длину)
# Python поддерживает отрицательные индексы для удобства

print("\n" + rasdelitel)
print("СРЕЗЫ (SLICING)")
print(rasdelitel)

# Срезы (slicing)
substring = str1[0:3]  # символы с индекса 0 до 3 (не включая 3)
print(f'Срез {str1}[0:3]: {substring}')
# В Python: str[0:3] - элегантный синтаксис срезов
# В C, C++: нужна функция substr() или ручное копирование
# В C#: str.Substring(0, 3) (метод с началом и длиной)
# В Go: str[0:3] (синтаксис срезов как в Python!)
# В JavaScript: str.substring(0, 3) или str.slice(0, 3)
# Python и Go имеют самый удобный синтаксис срезов

substring = str1[2:]   # с индекса 2 до конца
print(f'Срез {str1}[2:]: {substring}')
# В Python: str[2:] - с индекса до конца (опускаем конечный индекс)
# В C#: str.Substring(2) (метод без длины)
# В Go: str[2:] (аналогично Python)
# В JavaScript: str.slice(2) или str.substring(2)

substring = str1[:4]   # с начала до индекса 4
print(f'Срез {str1}[:4]: {substring}')
# В Python: str[:4] - с начала до индекса (опускаем начальный индекс)
# В C#: str.Substring(0, 4) (нужно указывать начало)
# В Go: str[:4] (аналогично Python)
# В JavaScript: str.slice(0, 4) или str.substring(0, 4)

# Проверка вхождения (in)
print(f'Py в {str1}: {"Py" in str1}')          # True
print(f'Java в {str1}: {"Java" in str1}')        # False

# Сравнение строк
print(f'\n{str1} == {str3}: {str1 == str3}')     # False (регистр важен!)
print(f'{str1}.lower() == {str3}: {str1.lower() == str3}')  # True

# Полезные методы строк
print("\nМетоды строк:")
print(f'{str1}.upper(): {str1.upper()}')         # Верхний регистр
print(f'{str1}.lower(): {str1.lower()}')         # Нижний регистр
print(f'{str1}.replace("Py", "My"): {str1.replace("Py", "My")}')  # Замена

text = "  hello world  "
print(f'{text}.strip(): {text.strip()}')         # Удаление пробелов по краям

sentence = "Python is awesome"
words = sentence.split()  # Разбить на слова
print(f'{sentence}.split(): {words}')

# Форматирование строк
name = "Иван"
age = 25
print(f'\nФорматирование: Меня зовут {name}, мне {age} лет')
# В Python: f"Меня зовут {name}, мне {age} лет" (f-строки, Python 3.6+)
# В C: printf("Меня зовут %s, мне %d лет", name, age) (функция printf)
# В C++: std::format("Меня зовут {}, мне {} лет", name, age) (C++20)
# В C#: $"Меня зовут {name}, мне {age} лет" (интерполяция строк)
# В Go: fmt.Sprintf("Меня зовут %s, мне %d лет", name, age) (функция)
# В JavaScript: `Меня зовут ${name}, мне ${age} лет` (шаблонные строки)
# Python f-строки и C# интерполяция - самые читаемые варианты

print("\n" + rasdelitel)
print("СОСТАВНЫЕ ОПЕРАЦИИ (AUGMENTED ASSIGNMENT)")
print(rasdelitel)

# Эти операторы комбинируют операцию с присваиванием

x = 10
print(f"Начальное значение x = {x}")
print(rasdelitel)

x += 5  # эквивалентно x = x + 5
print(f"x += 5  →  x = {x}")

x -= 3  # эквивалентно x = x - 3
print(f"x -= 3  →  x = {x}")

x *= 2  # эквивалентно x = x * 2
print(f"x *= 2  →  x = {x}")

x /= 4  # эквивалентно x = x / 4
print(f"x /= 4  →  x = {x}")

x //= 2  # эквивалентно x = x // 2
print(f"x //= 2  →  x = {x}")

# Работает и со строками
text = "Hello"
print(f'\nНачальное значение text = {text}')
text += " World"  # конкатенация
print(f'text += " World"  →  text = {text}')

text *= 2  # повторение
print(f'text *= 2  →  text = {text}')

print("\n" + rasdelitel)
print("ОПЕРАЦИИ С ТИПОМ NONE")
print(rasdelitel)

# None - специальное значение, обозначающее отсутствие значения
value = None
print(f"value = {value}")
print(f"Тип: {type(value)}")
print(rasdelitel)

# Проверка на None
if value is None:
    print("Значение не установлено (None)")
# В Python: if value is None: (оператор is для проверки идентичности)
# В C, C++: if (ptr == NULL) (проверка указателя)
# В C#: if (value == null) или if (value is null) (C# 7.0+)
# В Go: if value == nil (проверка nil)
# В JavaScript: if (value === null) (строгое сравнение)
# Python использует is для проверки None, что более явно

# Сравнение с None - используйте 'is', а не '=='
print(f"value is None: {value is None}")      # ✅ Правильно
print(f"value == None: {value == None}")      # Работает, но не рекомендуется
# В Python: is проверяет идентичность объектов (тот же объект в памяти)
#           == проверяет равенство значений (может быть переопределено)
# В других языках обычно только == или === для сравнения с null/nil

# None в логическом контексте считается False
if not value:
    print("None в логическом контексте = False")

print("\n" + rasdelitel)
print("ПРЕОБРАЗОВАНИЕ ТИПОВ (TYPE CASTING)")
print(rasdelitel)

# Преобразование в int
float_num = 3.14
str_num = "42"
bool_val = True

print(f"int({float_num}) = {int(float_num)}")    # 3 (отбрасывает дробную часть)
print(f"int('{str_num}') = {int(str_num)}")      # 42
print(f"int({bool_val}) = {int(bool_val)}")      # 1 (True = 1, False = 0)
# В Python: int() - встроенная функция преобразования типов
# В C: (int)3.14 или atoi("42") (приведение типа или функция)
# В C++: static_cast<int>(3.14) или std::stoi("42")
# В C#: (int)3.14 или int.Parse("42") или Convert.ToInt32("42")
# В Go: int(3.14) или strconv.Atoi("42") (явное приведение или функция)
# В JavaScript: parseInt("42") или Number("42") (функции)
# Python имеет единообразный синтаксис int(), float(), str(), bool()

# Преобразование в float
int_num = 10
str_num = "3.14"

print(f"\nfloat({int_num}) = {float(int_num)}")  # 10.0
print(f"float('{str_num}') = {float(str_num)}")  # 3.14

# Преобразование в str
number = 42
pi = 3.14159

print(f"\nstr({number}) = '{str(number)}'")
print(f"str({pi}) = '{str(pi)}'")

# Преобразование в bool
# False: 0, 0.0, "", [], {}, None
# True: всё остальное
print(f"\nbool(0) = {bool(0)}")                  # False
print(f"bool(1) = {bool(1)}")                    # True
print(f"bool('') = {bool('')}")                  # False (пустая строка)
print(f"bool('text') = {bool('text')}")          # True
print(f"bool([]) = {bool([])}")                  # False (пустой список)
print(f"bool([1, 2]) = {bool([1, 2])}")          # True

print("\n" + rasdelitel)
print("ПОЛЕЗНЫЕ ВСТРОЕННЫЕ ФУНКЦИИ")
print(rasdelitel)

numbers = [10, 5, 8, 15, 3]
print(f"Список чисел: {numbers}")
print(rasdelitel)

# Максимум и минимум
print(f"max({numbers}) = {max(numbers)}")
print(f"min({numbers}) = {min(numbers)}")

# Сумма
print(f"sum({numbers}) = {sum(numbers)}")

# Абсолютное значение
print(f"\nabs(-10) = {abs(-10)}")
print(f"abs(10) = {abs(10)}")

# Возведение в степень
print(f"\npow(2, 3) = {pow(2, 3)}")  # 2^3 = 8
print(f"pow(2, 3, 5) = {pow(2, 3, 5)}")  # (2^3) % 5 = 3
# В Python: pow(2, 3, 5) - третий аргумент для модуля (оптимизировано)
# В C, C++: pow(2, 3) % 5 (две операции)
# В C#: (Math.Pow(2, 3) % 5) (две операции)
# В Go: (math.Pow(2, 3) % 5) (две операции)
# В JavaScript: (Math.pow(2, 3) % 5) (две операции)
# Python pow() с тремя аргументами оптимизирован для больших чисел

# Округление
print(f"\nround(3.14159) = {round(3.14159)}")
print(f"round(3.14159, 2) = {round(3.14159, 2)}")

print("\n" + rasdelitel)
print("ПРИОРИТЕТ ОПЕРАЦИЙ")
print(rasdelitel)

# Операторы выполняются в определённом порядке (от высшего к низшему приоритету)
print("""
ТАБЛИЦА ПРИОРИТЕТОВ ОПЕРАЦИЙ (от высшего к низшему):

1. ()                          - скобки (высший приоритет)
2. **                          - возведение в степень
3. +x, -x, ~x                  - унарные плюс, минус, побитовое НЕ
4. *, /, //, %                 - умножение, деление, целочисленное деление, остаток
5. +, -                        - сложение, вычитание
6. <<, >>                      - побитовые сдвиги
7. &                           - побитовое И
8. ^                           - побитовое исключающее ИЛИ
9. |                           - побитовое ИЛИ
10. ==, !=, <, >, <=, >=       - сравнения
    in, not in, is, is not     - проверки принадлежности и идентичности
11. not                        - логическое НЕ
12. and                        - логическое И
13. or                         - логическое ИЛИ
14. =, +=, -=, *=, /=, и т.д.  - присваивание (низший приоритет)
""")

print(rasdelitel)
print("ПРИМЕРЫ С АРИФМЕТИЧЕСКИМИ ОПЕРАЦИЯМИ")
print(rasdelitel)

# Умножение выполняется раньше сложения
result = 2 + 3 * 4
print(f"2 + 3 * 4 = {result}")
print(f"  Порядок: 3 * 4 = 12, затем 2 + 12 = 14\n")

# Скобки меняют порядок
result = (2 + 3) * 4
print(f"(2 + 3) * 4 = {result}")
print(f"  Порядок: 2 + 3 = 5, затем 5 * 4 = 20\n")

# Возведение в степень имеет самый высокий приоритет
result = 2 + 3 ** 2
print(f"2 + 3 ** 2 = {result}")
print(f"  Порядок: 3 ** 2 = 9, затем 2 + 9 = 11\n")

# Сложная комбинация
result = 2 + 3 * 4 ** 2
print(f"2 + 3 * 4 ** 2 = {result}")
print(f"  Порядок: 4 ** 2 = 16, затем 3 * 16 = 48, затем 2 + 48 = 50\n")

result = (2 + 3) * 4 ** 2
print(f"(2 + 3) * 4 ** 2 = {result}")
print(f"  Порядок: 2 + 3 = 5, затем 4 ** 2 = 16, затем 5 * 16 = 80\n")

print(rasdelitel)
print("АССОЦИАТИВНОСТЬ (направление выполнения)")
print(rasdelitel)

# Большинство операций - СЛЕВА НАПРАВО
result = 10 - 5 - 2
print(f"10 - 5 - 2 = {result}")
print(f"  Слева направо: (10 - 5) - 2 = 5 - 2 = 3\n")

result = 20 / 4 / 2
print(f"20 / 4 / 2 = {result}")
print(f"  Слева направо: (20 / 4) / 2 = 5.0 / 2 = 2.5\n")

# Возведение в степень - СПРАВА НАЛЕВО!
result = 2 ** 3 ** 2
print(f"2 ** 3 ** 2 = {result}")
print(f"  Справа налево: 2 ** (3 ** 2) = 2 ** 9 = 512")
print(f"  НЕ (2 ** 3) ** 2 = 8 ** 2 = 64!\n")

# Для ясности используйте скобки
result = (2 ** 3) ** 2
print(f"(2 ** 3) ** 2 = {result}")
print(f"  Явно указано: 8 ** 2 = 64\n")

print(rasdelitel)
print("ПРИОРИТЕТ ОПЕРАЦИЙ СРАВНЕНИЯ И ЛОГИЧЕСКИХ ОПЕРАЦИЙ")
print(rasdelitel)

# Сравнения выполняются раньше логических операций
result = 5 > 3 and 10 < 20
print(f"5 > 3 and 10 < 20 = {result}")
print(f"  Порядок: (5 > 3) and (10 < 20) = True and True = True\n")

# not имеет приоритет выше and
result = not False and True
print(f"not False and True = {result}")
print(f"  Порядок: (not False) and True = True and True = True\n")

result = not (False and True)
print(f"not (False and True) = {result}")
print(f"  Порядок: False and True = False, затем not False = True\n")

# and выполняется раньше or
result = True or False and False
print(f"True or False and False = {result}")
print(f"  Порядок: (False and False) = False, затем True or False = True\n")

result = (True or False) and False
print(f"(True or False) and False = {result}")
print(f"  Порядок: (True or False) = True, затем True and False = False\n")

print(rasdelitel)
print("СЛОЖНЫЕ ПРИМЕРЫ")
print(rasdelitel)

# Пример 1: Комбинация арифметики и сравнения
result = 10 + 5 > 12 and 20 / 4 == 5
print(f"10 + 5 > 12 and 20 / 4 == 5 = {result}")
print(f"  Порядок:")
print(f"  1. 10 + 5 = 15")
print(f"  2. 20 / 4 = 5.0")
print(f"  3. 15 > 12 = True")
print(f"  4. 5.0 == 5 = True")
print(f"  5. True and True = True\n")

# Пример 2: Всё вместе
result = 2 + 3 * 4 > 10 and not 5 < 3 or 8 == 8
print(f"2 + 3 * 4 > 10 and not 5 < 3 or 8 == 8 = {result}")
print(f"  Порядок:")
print(f"  1. 3 * 4 = 12")
print(f"  2. 2 + 12 = 14")
print(f"  3. 14 > 10 = True")
print(f"  4. 5 < 3 = False")
print(f"  5. not False = True")
print(f"  6. 8 == 8 = True")
print(f"  7. True and True = True")
print(f"  8. True or True = True\n")

# Пример 3: С цепочкой сравнений (особенность Python!)
result = 1 < 2 < 3 < 4
print(f"1 < 2 < 3 < 4 = {result}")
print(f"  Эквивалентно: (1 < 2) and (2 < 3) and (3 < 4) = True\n")
# В Python: можно писать цепочки сравнений 1 < 2 < 3 < 4
# В C, C++, C#, Go, JavaScript: нужно (1 < 2) && (2 < 3) && (3 < 4)
# Python автоматически разворачивает цепочку в логическое И
# Это делает код более читаемым для проверки диапазонов

x = 5
result = 0 < x <= 10
print(f"0 < 5 <= 10 = {result}")
print(f"  Эквивалентно: (0 < 5) and (5 <= 10) = True\n")

print(rasdelitel)
print("РЕКОМЕНДАЦИИ ПО ИСПОЛЬЗОВАНИЮ")
print(rasdelitel)
print("""
1. ✅ ИСПОЛЬЗУЙТЕ СКОБКИ для ясности, даже если они не обязательны:
   Плохо:  result = x + y * z > a and b or c
   Хорошо: result = ((x + (y * z)) > a) and b) or c

2. ✅ РАЗБИВАЙТЕ сложные выражения на несколько строк:
   temp = y * z
   sum_val = x + temp
   result = (sum_val > a and b) or c

3. ✅ ИСПОЛЬЗУЙТЕ цепочки сравнений в Python:
   Вместо: if x > 0 and x < 10:
   Пишите:  if 0 < x < 10:

4. ⚠️ ОСТОРОЖНО с возведением в степень - справа налево:
   2 ** 3 ** 2 = 2 ** 9 = 512 (не 64!)

5. ✅ ПОМНИТЕ о приоритете логических операций:
   not > and > or
   
6. ✅ СРАВНЕНИЯ всегда выполняются раньше логических операций:
   x > 5 and y < 10  # Сравнения выполнятся первыми
""")

print("\n" + rasdelitel)
print("ИТОГИ")
print(rasdelitel)
print("""
Основные операции с простыми типами:

ЧИСЛА (int, float):
  +, -, *, /, //, %, **    - арифметические операции
  ==, !=, <, >, <=, >=     - сравнения
  abs(), round(), pow()    - встроенные функции

БУЛЕВЫ ЗНАЧЕНИЯ (bool):
  and, or, not             - логические операции
  True, False              - значения

СТРОКИ (str):
  +, *                     - конкатенация и повторение
  [n], [n:m]               - индексация и срезы
  in, not in               - проверка вхождения
  .upper(), .lower()       - методы преобразования
  .strip(), .split()       - методы обработки

СОСТАВНЫЕ ОПЕРАТОРЫ:
  +=, -=, *=, /=, //=, %=  - операция + присваивание

ПРЕОБРАЗОВАНИЕ ТИПОВ:
  int(), float(), str(), bool()  - явное преобразование
""")
