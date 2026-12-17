"""
УСЛОВНЫЕ ОПЕРАТОРЫ И ОПЕРАТОРЫ ВЕТВЛЕНИЯ В PYTHON

Условные операторы позволяют программе принимать решения и выполнять разные
блоки кода в зависимости от выполнения определенных условий.

ОСНОВНЫЕ ТЕМЫ:
1. Оператор if
2. Оператор if-else
3. Оператор if-elif-else
4. Операторы сравнения
5. Логические операторы (and, or, not)
6. Truthy и Falsy значения
7. Вложенные условия
8. Тернарный оператор
9. Операторы принадлежности (in, not in)
10. Операторы идентичности (is, is not)
11. Оператор match-case (Python 3.10+)
12. Практические примеры
"""

# ============================================================================
# ЧАСТЬ 1: ОПЕРАТОР IF (ПРОСТОЕ УСЛОВИЕ)
# ============================================================================
rasdelitel = "─" * 50
print(rasdelitel)
print("ЧАСТЬ 1: ОПЕРАТОР IF - ПРОСТОЕ УСЛОВИЕ")
print(rasdelitel)
print()

# --- Базовый синтаксис ---

print("1. Базовый синтаксис оператора if")
print(rasdelitel)

# Простое условие
age = 20
print(f"Возраст: {age}")

if age >= 18:
    print("Вы совершеннолетний")
    print("Добро пожаловать!")

print()

# ВАЖНО: В Python используется отступ (обычно 4 пробела) для определения блока кода
# Без отступа код не будет частью условия
# В Python: отступы определяют блоки кода (без фигурных скобок)
# В C, C++, C#, Go, JavaScript: фигурные скобки { } определяют блоки
# Python использует отступы для читаемости и единообразия кода

temperature = 25
print(f"Температура: {temperature}°C")

if temperature > 30:
    print("Жарко! Включите кондиционер")
    print("Пейте больше воды")
# Эта строка выполнится в любом случае (нет отступа)
print("Хорошего дня!")
print()

# --- Условия с разными операторами сравнения ---

print("2. Операторы сравнения")
print(rasdelitel)

x = 10
print(f"x = {x}")
print()

# Больше
if x > 5:
    print(f"x > 5: True")

# Меньше
if x < 20:
    print(f"x < 20: True")

# Больше или равно
if x >= 10:
    print(f"x >= 10: True")

# Меньше или равно
if x <= 10:
    print(f"x <= 10: True")

# Равно
if x == 10:
    print(f"x == 10: True")

# Не равно
if x != 5:
    print(f"x != 5: True")

print()

# --- Условия со строками ---

print("3. Условия со строками")
print(rasdelitel)

name = "Алиса"
print(f"Имя: {name}")

if name == "Алиса":
    print("Привет, Алиса!")

# Сравнение строк учитывает регистр
if name == "алиса":
    print("Это не выполнится")
else:
    print("Регистр имеет значение!")

# Сравнение без учета регистра
if name.lower() == "алиса":
    print("Сравнение без учета регистра работает!")

print()

# ============================================================================
# ЧАСТЬ 2: ОПЕРАТОР IF-ELSE
# ============================================================================

print(rasdelitel)
print("ЧАСТЬ 2: ОПЕРАТОР IF-ELSE")
print(rasdelitel)
print()

# --- Базовый if-else ---

print("1. Конструкция if-else")
print(rasdelitel)

age = 15
print(f"Возраст: {age}")

if age >= 18:
    print("Вы можете голосовать")
else:
    print("Вы еще не достигли возраста для голосования")
    print(f"Подождите еще {18 - age} лет")

print()

# --- Четное или нечетное число ---

print("2. Проверка четности числа")
print(rasdelitel)

number = 42
print(f"Число: {number}")

if number % 2 == 0:
    print("Число четное")
else:
    print("Число нечетное")

print()

# --- Проверка знака числа ---

print("3. Определение знака числа")
print(rasdelitel)

value = -5
print(f"Значение: {value}")

if value >= 0:
    print("Число положительное или ноль")
else:
    print("Число отрицательное")

print()

# ============================================================================
# ЧАСТЬ 3: ОПЕРАТОР IF-ELIF-ELSE
# ============================================================================

print(rasdelitel)
print("ЧАСТЬ 3: ОПЕРАТОР IF-ELIF-ELSE (МНОЖЕСТВЕННЫЙ ВЫБОР)")
print(rasdelitel)
print()

# --- Базовый if-elif-else ---

print("1. Конструкция if-elif-else")
print(rasdelitel)

score = 85
print(f"Оценка: {score}")

if score >= 90:
    print("Отлично! Оценка: A")
elif score >= 80:
    print("Хорошо! Оценка: B")
elif score >= 70:
    print("Удовлетворительно. Оценка: C")
elif score >= 60:
    print("Слабо. Оценка: D")
else:
    print("Неудовлетворительно. Оценка: F")

print()

# ВАЖНО: Проверки выполняются последовательно сверху вниз
# Как только одно условие истинно, остальные не проверяются

print("2. Порядок проверки условий важен!")
print(rasdelitel)

x = 15
print(f"x = {x}")

# Правильный порядок (от большего к меньшему)
if x > 20:
    print("x больше 20")
elif x > 10:
    print("x больше 10")  # Это выполнится
elif x > 5:
    print("x больше 5")   # Это НЕ выполнится, хотя условие истинно

print()

# --- Определение времени суток ---

print("3. Определение времени суток")
print(rasdelitel)

hour = 14
print(f"Время: {hour}:00")

if hour < 6:
    print("Ночь")
elif hour < 12:
    print("Утро")
elif hour < 18:
    print("День")
elif hour < 22:
    print("Вечер")
else:
    print("Ночь")

print()

# --- Классификация температуры ---

print("4. Классификация температуры")
print(rasdelitel)

temp = 28
print(f"Температура: {temp}°C")

if temp < 0:
    print("Мороз")
elif temp < 10:
    print("Холодно")
elif temp < 20:
    print("Прохладно")
elif temp < 30:
    print("Комфортно")
else:
    print("Жарко")

print()

# ============================================================================
# ЧАСТЬ 4: ЛОГИЧЕСКИЕ ОПЕРАТОРЫ
# ============================================================================

print(rasdelitel)
print("ЧАСТЬ 4: ЛОГИЧЕСКИЕ ОПЕРАТОРЫ (AND, OR, NOT)")
print(rasdelitel)
print()

# --- Оператор AND (И) ---

print("1. Оператор AND - все условия должны быть истинными")
print(rasdelitel)

age = 25
has_license = True

print(f"Возраст: {age}, Есть права: {has_license}")

if age >= 18 and has_license:
    print("Вы можете водить автомобиль")
else:
    print("Вы не можете водить автомобиль")

print()

# Несколько условий с AND
temperature = 22
humidity = 45

print(f"Температура: {temperature}°C, Влажность: {humidity}%")

if temperature >= 20 and temperature <= 26 and humidity < 60:
    print("Идеальные условия для работы!")

print()

# --- Оператор OR (ИЛИ) ---

print("2. Оператор OR - хотя бы одно условие должно быть истинным")
print(rasdelitel)

day = "Воскресенье"
is_holiday = False

print(f"День: {day}, Праздник: {is_holiday}")

if day == "Суббота" or day == "Воскресенье" or is_holiday:
    print("Выходной день! Отдыхайте!")
else:
    print("Рабочий день")

print()

# --- Оператор NOT (НЕ) ---

print("3. Оператор NOT - инверсия условия")
print(rasdelitel)

is_raining = False
print(f"Идет дождь: {is_raining}")

if not is_raining:
    print("Можно идти на прогулку!")
else:
    print("Лучше остаться дома")

print()

# --- Комбинация операторов ---

print("4. Комбинация логических операторов")
print(rasdelitel)

age = 25
is_student = True
has_discount_card = False

print(f"Возраст: {age}, Студент: {is_student}, Карта скидок: {has_discount_card}")

# Скобки помогают группировать условия
if (age < 18 or is_student) and not has_discount_card:
    print("Вы получаете скидку 10%")
elif has_discount_card:
    print("Вы получаете скидку 20%")
else:
    print("Скидки нет")

print()

# --- Приоритет логических операторов ---

print("5. Приоритет операторов: NOT > AND > OR")
print(rasdelitel)

a = True
b = False
c = True

print(f"a = {a}, b = {b}, c = {c}")
print()

# Без скобок
result1 = a or b and c
print(f"a or b and c = {result1}")
print("  => Сначала выполняется 'b and c', затем 'a or результат'")

# Со скобками для явности
result2 = a or (b and c)
print(f"a or (b and c) = {result2}")

result3 = (a or b) and c
print(f"(a or b) and c = {result3}")

print()

# --- Short-circuit evaluation (ленивое вычисление) ---

print("6. Короткие вычисления (short-circuit evaluation)")
print(rasdelitel)

# AND: если первое условие False, второе не проверяется
x = 5
print(f"x = {x}")

if x > 10 and x < 20:
    print("Это не выполнится")
print("  => x > 10 ложно, поэтому x < 20 даже не проверялось")

print()

# OR: если первое условие True, второе не проверяется
if x < 10 or x > 20:
    print("Выполнилось!")
print("  => x < 10 истинно, поэтому x > 20 даже не проверялось")

print()

# Практическое применение: защита от деления на ноль
divisor = 0
print(f"divisor = {divisor}")

if divisor != 0 and 10 / divisor > 2:
    print("Результат больше 2")
else:
    print("Деление не выполнено")
print("  => Сначала проверяется divisor != 0, деление не происходит")

print()

# ============================================================================
# ЧАСТЬ 5: TRUTHY И FALSY ЗНАЧЕНИЯ
# ============================================================================

print(rasdelitel)
print("ЧАСТЬ 5: TRUTHY И FALSY ЗНАЧЕНИЯ")
print(rasdelitel)
print()

print("В Python многие значения могут использоваться в условиях")
print("Некоторые значения считаются 'ложными' (Falsy), остальные - 'истинными' (Truthy)")
print()

# --- Falsy значения ---

print("1. Falsy значения (считаются False в условиях)")
print(rasdelitel)

falsy_values = [
    (False, "False"),
    (None, "None"),
    (0, "0 (число ноль)"),
    (0.0, "0.0 (дробный ноль)"),
    ("", "'' (пустая строка)"),
    ([], "[] (пустой список)"),
    ((), "() (пустой кортеж)"),
    ({}, "{} (пустой словарь)"),
    (set(), "set() (пустое множество)")
]

for value, description in falsy_values:
    if value:
        print(f"{description}: истинно")
    else:
        print(f"{description}: ЛОЖНО")

print()

# --- Truthy значения ---

print("2. Truthy значения (считаются True в условиях)")
print(rasdelitel)

truthy_values = [
    (True, "True"),
    (1, "1 (любое ненулевое число)"),
    (-1, "-1 (отрицательное число)"),
    ("текст", "'текст' (непустая строка)"),
    ([1, 2], "[1, 2] (непустой список)"),
    ((1,), "(1,) (непустой кортеж)"),
    ({'a': 1}, "{'a': 1} (непустой словарь)")
]

for value, description in truthy_values:
    if value:
        print(f"{description}: ИСТИННО")
    else:
        print(f"{description}: ложно")

print()

# --- Практическое применение ---

print("3. Практическое применение")
print(rasdelitel)

# Проверка пустоты списка
shopping_list = []
print(f"Список покупок: {shopping_list}")

if shopping_list:
    print("Есть товары в списке")
else:
    print("Список покупок пуст")

print()

# Проверка наличия строки
username = ""
print(f"Имя пользователя: '{username}'")

if username:
    print(f"Добро пожаловать, {username}!")
else:
    print("Имя пользователя не указано")

print()

# Проверка на None
data = None
print(f"data = {data}")

if data is None:
    print("Данные отсутствуют")
    
# Альтернатива (не рекомендуется для None)
if not data:
    print("data ложно (может быть None, 0, [], и т.д.)")

print()

# ============================================================================
# ЧАСТЬ 6: ВЛОЖЕННЫЕ УСЛОВИЯ
# ============================================================================

print(rasdelitel)
print("ЧАСТЬ 6: ВЛОЖЕННЫЕ УСЛОВИЯ")
print(rasdelitel)
print()

# --- Простая вложенность ---

print("1. Простая вложенность")
print(rasdelitel)

age = 25
has_ticket = True

print(f"Возраст: {age}, Есть билет: {has_ticket}")

if age >= 18:
    print("Вы совершеннолетний")
    if has_ticket:
        print("  => Можете пройти на мероприятие")
    else:
        print("  => Нужно купить билет")
else:
    print("Вход только для взрослых")

print()

# --- Множественная вложенность ---

print("2. Множественная вложенность")
print(rasdelitel)

number = 42
print(f"Число: {number}")

if number > 0:
    print("Число положительное")
    if number % 2 == 0:
        print("  => Четное положительное число")
        if number > 100:
            print("      => Большое четное положительное число")
        else:
            print("      => Небольшое четное положительное число")
    else:
        print("  => Нечетное положительное число")
elif number < 0:
    print("Число отрицательное")
else:
    print("Число равно нулю")

print()

# --- Вложенность vs логические операторы ---

print("3. Вложенность vs логические операторы")
print(rasdelitel)

age = 25
income = 50000

print(f"Возраст: {age}, Доход: {income}")
print()

# Вариант 1: Вложенные условия
print("Вариант 1: Вложенные условия")
if age >= 21:
    if income >= 30000:
        print("  Кредит одобрен")
    else:
        print("  Недостаточный доход")
else:
    print("  Недостаточный возраст")

print()

# Вариант 2: Логический оператор AND (более читаемо)
print("Вариант 2: Использование AND")
if age >= 21 and income >= 30000:
    print("  Кредит одобрен")
else:
    print("  Кредит не одобрен")

print()

# ============================================================================
# ЧАСТЬ 7: ТЕРНАРНЫЙ ОПЕРАТОР (УСЛОВНОЕ ВЫРАЖЕНИЕ)
# ============================================================================

print(rasdelitel)
print("ЧАСТЬ 7: ТЕРНАРНЫЙ ОПЕРАТОР (УСЛОВНОЕ ВЫРАЖЕНИЕ)")
print(rasdelitel)
print()

# Синтаксис: значение_если_истина if условие else значение_если_ложь

print("1. Базовый синтаксис")
print(rasdelitel)

age = 20
print(f"Возраст: {age}")

# Обычный if-else
if age >= 18:
    status = "Взрослый"
else:
    status = "Несовершеннолетний"
print(f"Статус (if-else): {status}")

# Тернарный оператор (компактнее)
status = "Взрослый" if age >= 18 else "Несовершеннолетний"
print(f"Статус (тернарный): {status}")

print()

# --- Примеры использования ---

print("2. Примеры использования")
print(rasdelitel)

# Определение знака числа
number = -5
sign = "положительное" if number >= 0 else "отрицательное"
print(f"Число {number} - {sign}")

# Четное или нечетное
num = 42
parity = "четное" if num % 2 == 0 else "нечетное"
print(f"Число {num} - {parity}")

# Минимум из двух чисел
a, b = 10, 20
minimum = a if a < b else b
print(f"Минимум из {a} и {b}: {minimum}")

print()

# --- Вложенные тернарные операторы ---

print("3. Вложенные тернарные операторы (не рекомендуется)")
print(rasdelitel)

score = 85
print(f"Оценка: {score}")

# Читаемо, но сложновато
grade = "A" if score >= 90 else "B" if score >= 80 else "C" if score >= 70 else "D"
print(f"Оценка: {grade}")

# Лучше использовать обычный if-elif-else для множественного выбора

print()

# --- Практическое применение ---

print("4. Практическое применение")
print(rasdelitel)

# Установка значения по умолчанию
username = ""
display_name = username if username else "Гость"
print(f"Отображаемое имя: {display_name}")

# Ограничение значения
value = 150
max_value = 100
limited = value if value <= max_value else max_value
print(f"Ограниченное значение: {limited}")

print()

# ============================================================================
# ЧАСТЬ 8: ОПЕРАТОРЫ ПРИНАДЛЕЖНОСТИ (IN, NOT IN)
# ============================================================================

print(rasdelitel)
print("ЧАСТЬ 8: ОПЕРАТОРЫ ПРИНАДЛЕЖНОСТИ (IN, NOT IN)")
print(rasdelitel)
print()

# --- Оператор IN со списками ---

print("1. Оператор IN со списками")
print(rasdelitel)

fruits = ["яблоко", "банан", "апельсин", "киви"]
print(f"Фрукты: {fruits}")

if "банан" in fruits:
    print("Банан есть в списке!")

if "груша" not in fruits:
    print("Груши нет в списке")

print()

# --- Оператор IN со строками ---

print("2. Оператор IN со строками (поиск подстроки)")
print(rasdelitel)

text = "Python - это мощный язык программирования"
print(f"Текст: {text}")

if "Python" in text:
    print("Слово 'Python' найдено в тексте")

if "Java" not in text:
    print("Слово 'Java' не найдено в тексте")

# Проверка содержания
email = "user@example.com"
print(f"\nEmail: {email}")

if "@" in email and "." in email:
    print("Email выглядит корректно")
else:
    print("Некорректный email")

print()

# --- Оператор IN со словарями ---

print("3. Оператор IN со словарями (проверка ключей)")
print(rasdelitel)

user = {
    "name": "Алиса",
    "age": 30,
    "city": "Москва"
}

print(f"Пользователь: {user}")

if "name" in user:
    print(f"Имя пользователя: {user['name']}")

if "email" not in user:
    print("Email не указан")

print()

# --- Оператор IN с множествами ---

print("4. Оператор IN с множествами (быстрая проверка)")
print(rasdelitel)

# Множества (set) обеспечивают очень быструю проверку принадлежности O(1)
allowed_users = {"admin", "moderator", "user123", "alice"}
print(f"Разрешенные пользователи: {allowed_users}")

current_user = "admin"
print(f"Текущий пользователь: {current_user}")

if current_user in allowed_users:
    print("Доступ разрешен")
else:
    print("Доступ запрещен")

print()

# --- Оператор IN с кортежами ---

print("5. Оператор IN с кортежами")
print(rasdelitel)

# Проверка диапазона значений
valid_grades = ("A", "B", "C", "D", "F")
student_grade = "B"

print(f"Допустимые оценки: {valid_grades}")
print(f"Оценка студента: {student_grade}")

if student_grade in valid_grades:
    print("Оценка корректна")
else:
    print("Некорректная оценка")

print()

# ============================================================================
# ЧАСТЬ 9: ОПЕРАТОРЫ ИДЕНТИЧНОСТИ (IS, IS NOT)
# ============================================================================

print(rasdelitel)
print("ЧАСТЬ 9: ОПЕРАТОРЫ ИДЕНТИЧНОСТИ (IS, IS NOT)")
print(rasdelitel)
print()

print("Оператор 'is' проверяет, являются ли два объекта ОДНИМ И ТЕМ ЖЕ объектом")
print("Оператор '==' проверяет, равны ли ЗНАЧЕНИЯ объектов")
print()

# --- Разница между IS и == ---

print("1. Разница между 'is' и '=='")
print(rasdelitel)

a = [1, 2, 3]
b = [1, 2, 3]
c = a

print(f"a = {a}")
print(f"b = {b}")
print(f"c = a")
print()

print(f"a == b: {a == b}  (значения равны)")
print(f"a is b: {a is b}  (разные объекты в памяти)")
print()

print(f"a == c: {a == c}  (значения равны)")
print(f"a is c: {a is c}  (один и тот же объект!)")
print()

# --- Проверка на None ---

print("2. Проверка на None (ВСЕГДА используйте 'is')")
print(rasdelitel)

value = None
print(f"value = {value}")

# Правильно
if value is None:
    print("value равно None (правильная проверка)")

# Работает, но не рекомендуется
if value == None:
    print("value == None тоже работает, но не рекомендуется")

print()

# --- Проверка на True/False ---

print("3. Проверка булевых значений")
print(rasdelitel)

flag = True
print(f"flag = {flag}")

# Правильно для проверки идентичности с True/False
if flag is True:
    print("flag точно True (не просто truthy)")

# Обычно достаточно просто:
if flag:
    print("flag истинно")

print()

# Разница важна:
empty_list = []
print(f"empty_list = {empty_list}")

if not empty_list:
    print("empty_list пустой (falsy)")

if empty_list is not True:
    print("empty_list не является объектом True")

print()

# --- Особенности маленьких чисел ---

print("4. Особенность кеширования маленьких чисел в Python")
print(rasdelitel)

# Python кеширует маленькие целые числа (-5 до 256)
x = 10
y = 10
print(f"x = {x}, y = {y}")
print(f"x is y: {x is y}  (маленькие числа кешируются)")

# Большие числа не кешируются
x = 1000
y = 1000
print(f"\nx = {x}, y = {y}")
print(f"x is y: {x is y}  (большие числа не кешируются)")

print()

# ============================================================================
# ЧАСТЬ 10: ОПЕРАТОР MATCH-CASE (Python 3.10+)
# ============================================================================

print(rasdelitel)
print("ЧАСТЬ 10: ОПЕРАТОР MATCH-CASE (Python 3.10+)")
print(rasdelitel)
print()

import sys
python_version = sys.version_info

if python_version >= (3, 10):
    print("1. Базовый синтаксис match-case")
    print(rasdelitel)
    
    # Простое сопоставление
    status_code = 404
    print(f"HTTP статус код: {status_code}")
    
    match status_code:
        case 200:
            print("Успешно")
        case 404:
            print("Не найдено")
        case 500:
            print("Ошибка сервера")
        case _:
            print("Неизвестный код")
    
    print()
    
    # Сопоставление с условиями (guards)
    print("2. Сопоставление с условиями")
    print(rasdelitel)
    
    age = 25
    print(f"Возраст: {age}")
    
    match age:
        case x if x < 0:
            print("Некорректный возраст")
        case x if x < 18:
            print("Несовершеннолетний")
        case x if x < 65:
            print("Взрослый")
        case _:
            print("Пенсионер")
    
    print()
    
    # Сопоставление с несколькими значениями
    print("3. Множественные значения")
    print(rasdelitel)
    
    day = "Суббота"
    print(f"День: {day}")
    
    match day:
        case "Понедельник" | "Вторник" | "Среда" | "Четверг" | "Пятница":
            print("Рабочий день")
        case "Суббота" | "Воскресенье":
            print("Выходной")
        case _:
            print("Неизвестный день")
    
    print()

else:
    print(f"Оператор match-case доступен с Python 3.10")
    print(f"Текущая версия: {python_version.major}.{python_version.minor}")
    print("Используйте if-elif-else как альтернативу")
    print()

# ============================================================================
# ЧАСТЬ 11: ПРАКТИЧЕСКИЕ ПРИМЕРЫ
# ============================================================================

print(rasdelitel)
print("ЧАСТЬ 11: ПРАКТИЧЕСКИЕ ПРИМЕРЫ")
print(rasdelitel)
print()

# --- Пример 1: Калькулятор ---

print("ПРИМЕР 1: Простой калькулятор")
print(rasdelitel)

a, b = 10, 5
operation = "+"

print(f"a = {a}, b = {b}, операция = '{operation}'")

if operation == "+":
    result = a + b
elif operation == "-":
    result = a - b
elif operation == "*":
    result = a * b
elif operation == "/":
    if b != 0:
        result = a / b
    else:
        result = "Ошибка: деление на ноль"
else:
    result = "Неизвестная операция"

print(f"Результат: {result}")
print()

# --- Пример 2: Проверка пароля ---

print("ПРИМЕР 2: Проверка надежности пароля")
print(rasdelitel)

password = "MyPass123!"
print(f"Пароль: {password}")

# Критерии надежности
has_length = len(password) >= 8
has_upper = any(c.isupper() for c in password)
has_lower = any(c.islower() for c in password)
has_digit = any(c.isdigit() for c in password)
has_special = any(not c.isalnum() for c in password)

print(f"  Длина >= 8: {has_length}")
print(f"  Есть заглавные: {has_upper}")
print(f"  Есть строчные: {has_lower}")
print(f"  Есть цифры: {has_digit}")
print(f"  Есть спецсимволы: {has_special}")
print()

if has_length and has_upper and has_lower and has_digit and has_special:
    print("Пароль надежный!")
elif has_length and (has_upper or has_lower) and has_digit:
    print("Пароль средней надежности")
else:
    print("Слабый пароль")

print()

# --- Пример 3: Определение сезона ---

print("ПРИМЕР 3: Определение сезона по месяцу")
print(rasdelitel)

month = 7
print(f"Месяц: {month}")

if month in [12, 1, 2]:
    season = "Зима"
elif month in [3, 4, 5]:
    season = "Весна"
elif month in [6, 7, 8]:
    season = "Лето"
elif month in [9, 10, 11]:
    season = "Осень"
else:
    season = "Некорректный месяц"

print(f"Сезон: {season}")
print()

# --- Пример 4: Вычисление скидки ---

print("ПРИМЕР 4: Система скидок")
print(rasdelitel)

price = 1500
is_member = True
quantity = 3

print(f"Цена: {price} руб.")
print(f"Член клуба: {is_member}")
print(f"Количество: {quantity}")
print()

# Расчет скидки
if is_member:
    discount = 0.10  # 10% для членов клуба
else:
    discount = 0

# Дополнительная скидка за количество
if quantity >= 5:
    discount += 0.15
elif quantity >= 3:
    discount += 0.05

# Ограничение максимальной скидки
if discount > 0.25:
    discount = 0.25

total = price * quantity * (1 - discount)

print(f"Скидка: {discount * 100}%")
print(f"Итого: {total:.2f} руб.")
print()

# --- Пример 5: Определение високосного года ---

print("ПРИМЕР 5: Определение високосного года")
print(rasdelitel)

year = 2024
print(f"Год: {year}")

# Правила: год високосный, если:
# - делится на 4 И НЕ делится на 100
# ИЛИ
# - делится на 400

if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print("Високосный год (366 дней)")
else:
    print("Обычный год (365 дней)")

print()

# --- Пример 6: Игра "Угадай число" ---

print("ПРИМЕР 6: Логика игры 'Угадай число'")
print(rasdelitel)

secret_number = 42
guess = 35

print(f"Загаданное число: {secret_number}")
print(f"Ваша попытка: {guess}")

if guess == secret_number:
    print("Поздравляем! Вы угадали!")
elif abs(guess - secret_number) <= 5:
    if guess < secret_number:
        print("Очень близко! Число чуть больше")
    else:
        print("Очень близко! Число чуть меньше")
elif guess < secret_number:
    print("Слишком мало!")
else:
    print("Слишком много!")

print()

# --- Пример 7: Валидация данных ---

print("ПРИМЕР 7: Валидация пользовательских данных")
print(rasdelitel)

username = "Alice123"
email = "alice@example.com"
age = 25

print(f"Имя пользователя: {username}")
print(f"Email: {email}")
print(f"Возраст: {age}")
print()

errors = []

# Проверка имени пользователя
if not username:
    errors.append("Имя пользователя не может быть пустым")
elif len(username) < 3:
    errors.append("Имя пользователя слишком короткое (минимум 3 символа)")
elif len(username) > 20:
    errors.append("Имя пользователя слишком длинное (максимум 20 символов)")

# Проверка email
if not email:
    errors.append("Email не может быть пустым")
elif "@" not in email or "." not in email:
    errors.append("Некорректный формат email")

# Проверка возраста
if age < 0:
    errors.append("Возраст не может быть отрицательным")
elif age < 13:
    errors.append("Регистрация доступна с 13 лет")
elif age > 150:
    errors.append("Некорректный возраст")

# Результат валидации
if errors:
    print("Ошибки валидации:")
    for error in errors:
        print(f"  - {error}")
else:
    print("Все данные корректны!")

print()

# ============================================================================
# ИТОГОВАЯ ШПАРГАЛКА
# ============================================================================

print(rasdelitel)
print("ШПАРГАЛКА ПО УСЛОВНЫМ ОПЕРАТОРАМ")
print(rasdelitel)
print()

cheatsheet = """
БАЗОВЫЕ КОНСТРУКЦИИ:
  if условие:
      блок_кода
  
  if условие:
      блок1
  else:
      блок2
  
  if условие1:
      блок1
  elif условие2:
      блок2
  else:
      блок3

ОПЕРАТОРЫ СРАВНЕНИЯ:
  ==    равно
  !=    не равно
  <     меньше
  >     больше
  <=    меньше или равно
  >=    больше или равно

ЛОГИЧЕСКИЕ ОПЕРАТОРЫ:
  and   логическое И (все условия должны быть True)
  or    логическое ИЛИ (хотя бы одно условие True)
  not   логическое НЕ (инверсия)

ОПЕРАТОРЫ ПРИНАДЛЕЖНОСТИ:
  in        элемент содержится в последовательности
  not in    элемент не содержится в последовательности

ОПЕРАТОРЫ ИДЕНТИЧНОСТИ:
  is        проверка на один и тот же объект
  is not    проверка на разные объекты

ТЕРНАРНЫЙ ОПЕРАТОР:
  значение1 if условие else значение2

FALSY ЗНАЧЕНИЯ:
  False, None, 0, 0.0, "", [], (), {}, set()

TRUTHY ЗНАЧЕНИЯ:
  Все остальное (True, любое ненулевое число, непустые коллекции)

ПРИОРИТЕТ ОПЕРАТОРОВ:
  1. not (наивысший)
  2. and
  3. or (наименьший)

СОВЕТЫ:
  - Используйте скобки для явной группировки условий
  - Проверяйте на None через 'is None', не '== None'
  - Используйте 'in' для проверки принадлежности
  - Избегайте глубокой вложенности (> 3 уровней)
  - Используйте тернарный оператор для простых случаев
  - Помните о коротких вычислениях (short-circuit)
"""

print(cheatsheet)

print(rasdelitel)
print("КОНЕЦ ПРИМЕРОВ")
print(rasdelitel)
