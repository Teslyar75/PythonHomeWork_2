"""
ТЕРНАРНЫЙ ОПЕРАТОР В PYTHON
============================

Тернарный оператор (или условное выражение) в Python — это компактный способ 
записи простой конструкции if-else в одну строку.

СИНТАКСИС:
    значение_если_истина if условие else значение_если_ложь

Автор: Учебный материал по Python
Дата: 2026-01-17
"""

# ============================================================================
# ПРИМЕР 1: БАЗОВОЕ ИСПОЛЬЗОВАНИЕ
# ============================================================================
rasdelitel = "─" * 50
print(rasdelitel)
print("ПРИМЕР 1: Базовое использование тернарного оператора")
print(rasdelitel)

# Классический if-else
age = 20
if age >= 18:
    status = "Совершеннолетний"
else:
    status = "Несовершеннолетний"
print(f"Классический if-else: {status}")

# То же самое с тернарным оператором
age = 20
status = "Совершеннолетний" if age >= 18 else "Несовершеннолетний"
print(f"Тернарный оператор: {status}")
# В Python: значение_если_истина if условие else значение_если_ложь
# В C, C++, C#, JavaScript: условие ? значение_если_истина : значение_если_ложь
# В Go: нет тернарного оператора, нужно использовать if-else
# Python использует обратный порядок (if-else в конце), что более читаемо

# Пример с несовершеннолетним
age = 15
status = "Совершеннолетний" if age >= 18 else "Несовершеннолетний"
print(f"Возраст {age}: {status}")

print()


# ============================================================================
# ПРИМЕР 2: РАБОТА С ЧИСЛАМИ
# ============================================================================

print(rasdelitel)
print("ПРИМЕР 2: Работа с числами")
print(rasdelitel)

# Определение максимального значения
a = 15
b = 10
maximum = a if a > b else b
print(f"Максимум из {a} и {b}: {maximum}")

# Определение минимального значения
minimum = a if a < b else b
print(f"Минимум из {a} и {b}: {minimum}")

# Определение четности числа
number = 7
result = "Четное" if number % 2 == 0 else "Нечетное"
print(f"Число {number} - {result}")

number = 8
result = "Четное" if number % 2 == 0 else "Нечетное"
print(f"Число {number} - {result}")

# Определение знака числа
num = -5
sign = "Положительное" if num > 0 else "Отрицательное" if num < 0 else "Ноль"
print(f"Число {num} - {sign}")
# В Python: вложенные тернарные операторы (if-else if-else)
# В C, C++, C#, JavaScript: num > 0 ? "Положительное" : (num < 0 ? "Отрицательное" : "Ноль")
# В Go: нужен if-else блок (нет тернарного оператора)
# Python синтаксис более читаемый для вложенных условий

print()


# ============================================================================
# ПРИМЕР 3: ИСПОЛЬЗОВАНИЕ В ФУНКЦИЯХ
# ============================================================================

print(rasdelitel)
print("ПРИМЕР 3: Использование в функциях")
print(rasdelitel)

def get_discount(is_member):
    """Возвращает скидку в зависимости от членства"""
    return 20 if is_member else 0

print(f"Скидка для члена клуба: {get_discount(True)}%")
print(f"Скидка для обычного клиента: {get_discount(False)}%")


def get_price_category(price):
    """Определяет категорию цены товара"""
    # очень "красивая запись", я в восторге от питона :)
    return "Дорогой" if price > 1000 else "Средний" if price > 500 else "Дешевый"

print(f"Товар за 1500₽: {get_price_category(1500)}")
print(f"Товар за 750₽: {get_price_category(750)}")
print(f"Товар за 300₽: {get_price_category(300)}")


def absolute_value(x):
    """Возвращает абсолютное значение числа"""
    return x if x >= 0 else -x

print(f"Модуль -10: {absolute_value(-10)}")
print(f"Модуль 10: {absolute_value(10)}")

print()


# ============================================================================
# ПРИМЕР 4: ВЛОЖЕННЫЕ ТЕРНАРНЫЕ ОПЕРАТОРЫ
# ============================================================================

print(rasdelitel)
print("ПРИМЕР 4: Вложенные тернарные операторы")
print(rasdelitel)

# Оценка по баллам
score = 85
grade = "A" if score >= 90 else "B" if score >= 80 else "C" if score >= 70 else "D"
print(f"Баллы: {score}, Оценка: {grade}")

score = 95
grade = "A" if score >= 90 else "B" if score >= 80 else "C" if score >= 70 else "D"
print(f"Баллы: {score}, Оценка: {grade}")

score = 65
grade = "A" if score >= 90 else "B" if score >= 80 else "C" if score >= 70 else "D"
print(f"Баллы: {score}, Оценка: {grade}")

# ВНИМАНИЕ: Вложенные тернарные операторы менее читаемы!
# Для сложных условий лучше использовать обычный if-elif-else

print()


# ============================================================================
# ПРИМЕР 5: В СПИСКОВЫХ ВКЛЮЧЕНИЯХ (LIST COMPREHENSION)
# ============================================================================

print(rasdelitel)
print("ПРИМЕР 5: Использование в списковых включениях")
print(rasdelitel)

# Классификация чисел на четные и нечетные
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
result = ["Четное" if n % 2 == 0 else "Нечетное" for n in numbers]
print(f"Числа: {numbers}")
print(f"Результат: {result}")

# Замена отрицательных чисел на ноль
values = [-5, 3, -2, 8, -1, 10]
positive_values = [x if x > 0 else 0 for x in values]
print(f"\nИсходный список: {values}")
print(f"Отрицательные заменены на 0: {positive_values}")

# Применение скидки к ценам
prices = [100, 500, 1500, 300, 2000]
discounted_prices = [p * 0.8 if p > 1000 else p for p in prices]
print(f"\nИсходные цены: {prices}")
print(f"Цены со скидкой (>1000₽): {discounted_prices}")

# Преобразование температур
celsius_temps = [-10, 0, 15, 25, 35]
fahrenheit = [c * 9/5 + 32 for c in celsius_temps]
comfort = ["Холодно" if c < 10 else "Комфортно" if c < 30 else "Жарко" 
           for c in celsius_temps]
print(f"\nЦельсий: {celsius_temps}")
print(f"Фаренгейт: {fahrenheit}")
print(f"Комфорт: {comfort}")

print()


# ============================================================================
# ПРИМЕР 6: ПРОВЕРКА НА None И ПУСТЫЕ ЗНАЧЕНИЯ
# ============================================================================

print(rasdelitel)
print("ПРИМЕР 6: Проверка на None и пустые значения")
print(rasdelitel)

# Установка значения по умолчанию
username = None
display_name = username if username is not None else "Гость"
print(f"Username: {username}, Display name: {display_name}")

username = "Иван"
display_name = username if username is not None else "Гость"
print(f"Username: {username}, Display name: {display_name}")

# Проверка на пустую строку (более короткий вариант)
username = ""
display_name = username if username else "Аноним"
print(f"\nUsername: '{username}', Display name: {display_name}")

username = "Мария"
display_name = username if username else "Аноним"
print(f"Username: '{username}', Display name: {display_name}")

# Работа со списками
data = []
message = "Данные получены" if data else "Нет данных"
print(f"\nСписок: {data}, Сообщение: {message}")

data = [1, 2, 3]
message = "Данные получены" if data else "Нет данных"
print(f"Список: {data}, Сообщение: {message}")

print()


# ============================================================================
# ПРИМЕР 7: В СЛОВАРЯХ И АРГУМЕНТАХ ФУНКЦИЙ
# ============================================================================

print(rasdelitel)
print("ПРИМЕР 7: Использование в словарях и аргументах функций")
print(rasdelitel)

# Динамическое создание словаря
is_premium = True
user_data = {
    "name": "Мария",
    "role": "admin" if is_premium else "user",
    "max_storage": 100 if is_premium else 10,
    "features": "Все функции" if is_premium else "Базовые функции"
}
print(f"Premium пользователь:")
for key, value in user_data.items():
    print(f"  {key}: {value}")

is_premium = False
user_data = {
    "name": "Петр",
    "role": "admin" if is_premium else "user",
    "max_storage": 100 if is_premium else 10,
    "features": "Все функции" if is_premium else "Базовые функции"
}
print(f"\nОбычный пользователь:")
for key, value in user_data.items():
    print(f"  {key}: {value}")


def greet(name, formal=False):
    """Приветствие в формальном или неформальном стиле"""
    greeting = f"Здравствуйте, {name}" if formal else f"Привет, {name}"
    return greeting

print(f"\n{greet('Петр', True)}")
print(f"{greet('Анна', False)}")


def calculate_tax(amount, is_business=False):
    """Расчет налога для физ. и юр. лиц"""
    tax_rate = 0.20 if is_business else 0.13
    tax = amount * tax_rate
    return tax

income = 100000
print(f"\nДоход: {income}₽")
print(f"Налог для физ. лица: {calculate_tax(income, False)}₽")
print(f"Налог для юр. лица: {calculate_tax(income, True)}₽")

print()


# ============================================================================
# ПРИМЕР 8: ПРАКТИЧЕСКИЙ ПРИМЕР - ВАЛИДАЦИЯ ДАННЫХ
# ============================================================================

print(rasdelitel)
print("ПРИМЕР 8: Практический пример - валидация данных")
print(rasdelitel)

def validate_password(password):
    """Проверка надежности пароля"""
    # Проверка длины пароля
    length_check = "✓ Длина OK" if len(password) >= 8 else "✗ Минимум 8 символов"
    
    # Проверка наличия цифр
    has_digit = any(char.isdigit() for char in password)
    digit_check = "✓ Есть цифры" if has_digit else "✗ Нужна хотя бы 1 цифра"
    
    # Проверка наличия заглавных букв
    has_upper = any(char.isupper() for char in password)
    upper_check = "✓ Есть заглавные" if has_upper else "✗ Нужна заглавная буква"
    
    return f"{length_check}\n{digit_check}\n{upper_check}"

print("Проверка пароля 'abc123':")
print(validate_password("abc123"))

print("\nПроверка пароля 'Abc123def':")
print(validate_password("Abc123def"))


def validate_email(email):
    """Простая валидация email"""
    has_at = "@" in email
    has_dot = "." in email
    status = "✓ Email корректный" if (has_at and has_dot) else "✗ Email некорректный"
    return status

print(f"\nEmail 'user@example.com': {validate_email('user@example.com')}")
print(f"Email 'invalid.email': {validate_email('invalid.email')}")

print()


# ============================================================================
# ПРИМЕР 9: СРАВНЕНИЕ С ТРАДИЦИОННЫМ IF-ELSE
# ============================================================================

print(rasdelitel)
print("ПРИМЕР 9: Когда использовать тернарный оператор, а когда нет")
print(rasdelitel)

# ХОРОШО: Простое условие - используем тернарный оператор
x = 10
result = "Положительное" if x > 0 else "Не положительное"
print(f"Простое условие (тернарный): x={x} -> {result}")

# ПЛОХО: Сложная логика - НЕ используем тернарный оператор
# Вложенные тернарные операторы сложно читать:
value = 50
category = "Малый" if value < 30 else "Средний" if value < 70 else "Большой" if value < 100 else "Огромный"
print(f"\nСложное условие (тернарный, ПЛОХО): value={value} -> {category}")

# ЛУЧШЕ использовать обычный if-elif-else для сложных условий:
value = 50
if value < 30:
    category = "Малый"
elif value < 70:
    category = "Средний"
elif value < 100:
    category = "Большой"
else:
    category = "Огромный"
print(f"Сложное условие (if-elif-else, ХОРОШО): value={value} -> {category}")

print()


# ============================================================================
# ИТОГИ И РЕКОМЕНДАЦИИ
# ============================================================================

print(rasdelitel)
print("ИТОГИ И РЕКОМЕНДАЦИИ")
print(rasdelitel)

print("""
ПРЕИМУЩЕСТВА ТЕРНАРНОГО ОПЕРАТОРА:
✓ Компактность кода
✓ Читаемость для простых условий
✓ Можно использовать прямо в выражениях
✓ Подходит для list comprehension и dict comprehension

КОГДА ИСПОЛЬЗОВАТЬ:
✓ Простые условия с двумя вариантами
✓ Присвоение значений на основе условия
✓ В списковых включениях
✓ Для установки значений по умолчанию

КОГДА НЕ ИСПОЛЬЗОВАТЬ:
✗ Сложная логика с множественными условиями
✗ Когда это ухудшает читаемость
✗ При необходимости выполнить несколько действий в каждой ветке
✗ Глубоко вложенные условия (более 2 уровней)

АЛЬТЕРНАТИВЫ:
- Обычный if-elif-else для множественных условий
- Словарь для маппинга значений
- Функции для сложной логики
""")

print(rasdelitel)
print("КОНЕЦ ПРИМЕРОВ")
print(rasdelitel)
