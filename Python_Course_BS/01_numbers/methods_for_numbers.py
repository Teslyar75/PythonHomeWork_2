def hello(name, age = 20):
    print(f"Hello, {name}! You are {age} years old.")
    # Эта функция возвращает None (ничего не возвращает явно)
    # переменные в функции являются локальными и не доступны вне функции

hello("John")
hello("Jane", 21)


def sum_numbers(a, b):
    result = a + b  # переменная result локальна внутри функции
    return result   # возвращает результат

# Даже если у нас есть переменная с тем же именем вне функции, это другая 
# переменная
result = sum_numbers(1, 2)
print(f"результат: {result}") # result здесь — это уже переменная на уровне 
# модуля (глобальная) и не влияет на переменную result внутри функции
# Проверим, видно ли result, созданный внутри функции, вне её:
# print(result) # Эта строка выведет глобальную переменную result, 
# локальный result внутри функции недоступен здесь


print(f"сумма чисел: {sum_numbers(1, 2)}") # 
print(sum_numbers(1, 2), 30)

# Пример:
def example():
    test = 100
    return test  # если не вернуть значение, то функция вернет None

new_result = example() # пример вызова функции
print(f"результат: {new_result}") # пример вывода результата функции


test = 5
print("test вне функции:", test)    # 5 (это глобальная переменная)
print("test из функции:", example())  # 100 (это значение, возвращённое из функции)
# print(test) внутри example() — это локальная переменная, она не влияет на глобальную test

# Вывод: переменные внутри функции являются локальными, даже если вернуть их из функции,
# Снаружи мы получаем только результат функции, но не саму переменную изнутри функции.

print(f"сумма чисел: {sum_numbers(1, 2)}")
print(f"сумма чисел: {sum_numbers(5.5, 7)}")# float + int = float   неявное преобразование типов


def multiply_numbers(a, b):
    result = a * b
    print(f"произведение чисел: {result}")
    return result # возвращает результат


multiply_numbers(1, 2)
multiply_numbers(5, 7)


def divide_numbers(a, b):
    result = a / b
    print(f"деление чисел: {result}")
    return result # возвращает результат


divide_numbers(1, 2)
divide_numbers(5, 7)


age = 20
print(type(age))
print(f"атрибуты числа: {dir(age)}")
# Примеры работы методов для класса числа (int и float):

# __abs__ - модуль числа (возвращает абсолютное значение, убирая знак)
print(age.__abs__())         # 20 (возвращает само число, если оно положительное)
print((-17).__abs__())       # 17 (отрицательное станет положительным)

# __add__ - сложение с другим числом (эквивалентно age + 5)
print(age.__add__(5))        # 25 (20 + 5)
print(age+5)                # 25 (20 + 5)

# __sub__ - вычитание из числа (эквивалентно age - 3)
print(age.__sub__(3))        # 17 (20 - 3)
print(age-3)                # 17 (20 - 3)

# __mul__ - умножение на другое число (эквивалентно age * 2)
print(age.__mul__(2))        # 40 (20 * 2)
print(age*2)                # 40 (20 * 2)

# __truediv__ - деление с остатком (эквивалентно age / 4, результат float)
print(age.__truediv__(4))    # 5.0 (20 / 4)
print(age/4)                # 5.0 (20 / 4)

# __floordiv__ - целочисленное деление (без остатка, эквивалентно age // 3)
print(age.__floordiv__(3))   # 6 (20 // 3)
print(age//3)                # 6 (20 // 3)

# __mod__ - остаток от деления (эквивалентно age % 6)
print(age.__mod__(6))        # 2 (20 % 6 = 2) 
print(age%6)                # 2 (20 % 6 = 2) 
 

# __pow__ - возведение числа в степень (эквивалентно age ** 2)
print(age.__pow__(2))        # 400 (20 ** 2)
print(age**2)                # 400 (20 ** 2)


# __neg__ - смена знака на противоположный (эквивалентно -age)
print(age.__neg__())         # -20
print(-age)                # -20

# __pos__ - возвращает положительное число, просто копирует значение (эквивалентно +age)
print(age.__pos__())         # 20
print(+age)                # 20

# __eq__ - сравнение на равенство (эквивалентно age == 20)
print(age.__eq__(20))        # True
print(age==20)                # True

# __ne__ - сравнение на неравенство (эквивалентно age != 21)
print(age.__ne__(21))        # True
print(age!=21)                # True

# __lt__, __le__, __gt__, __ge__ - стандартные числовые сравнения:
print(age.__lt__(25))        # True  (age < 25)
print(age<25)                # True  (age < 25) 
print(age.__le__(20))        # True  (age <= 20)
print(age<=20)                # True  (age <= 20)
print(age.__gt__(18))        # True  (age > 18)
print(age>18)                # True  (age > 18)
print(age.__ge__(30))        # False (age >= 30)
print(age>=30)                # False (age >= 30)
              # False (age >= 30)

# __int__, __float__ - преобразование типа (int → float, float → int)
print(float(age))            # 20.0 (int → float)
print(int(3.9))              # 3 (float → int, дробная часть отбрасывается)

# as_integer_ratio() - представление float как дроби (числитель, знаменатель)
print((3.5).as_integer_ratio()) # (7, 2) (3.5 = 7/2)

# bit_count() - количество единичных битов в двоичном представлении числа (только int)
print((15).bit_count())      # 4 (число 15 = 1111b, четыре единицы)

# bit_length() - минимальное количество битов для представления числа в двоичной форме (только int)
print((age).bit_length())    # 5 (20=10100b, 5 бит)

# to_bytes(length, byteorder) - представление числа в виде байтов (например, для передачи по сети)
print((260).to_bytes(2, 'big'))  # b'\x01\x04' (260 в 2 байтах: 01 04, big-endian)

# from_bytes() - преобразование массива байтов обратно в число (чаще всего используется в обработке файлов/сетей)
print(int.from_bytes(b'\x01\x04', 'big'))  # 260

# conjugate() - возвращает сопряжённое число (для действительных чисел просто само число, для комплексных - поменяет знак мнимой части)
print((7).conjugate())       # 7   (действительное число, не меняется)
print((5.2).conjugate())     # 5.2 (то же для float)

# numerator/denominator - доступно для float и rational; позволяет получить дробное представление
f = 1.75
print(f.as_integer_ratio())  # (7, 4) (1.75 = 7/4)
num, denom = f.as_integer_ratio()
print("numerator:", num)     # numerator: 7   (числитель)
print("denominator:", denom) # denominator: 4 (знаменатель)

# real, imag - действительная и мнимая часть числа (актуально для комплексных чисел, для int/float: imag всегда 0)
print((5).real)              # 5   (действительная часть)
print((5).imag)              # 0   (мнимая часть)

# is_integer() - проверяет, является ли float целым числом (без дробной части)
print((7.0).is_integer())    # True  (7.0 - это целое)
print((7.1).is_integer())    # False (7.1 - не целое)

