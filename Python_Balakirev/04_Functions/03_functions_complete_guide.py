"""
ПОЛНОЕ РУКОВОДСТВО ПО ФУНКЦИЯМ В PYTHON

Функция - это блок кода, который выполняет определенную задачу и может быть
вызван многократно. Функции помогают:
    - Организовать код
    - Избежать дублирования
    - Упростить отладку и тестирование
    - Повысить читаемость кода

Этот файл содержит полное руководство по всем аспектам работы с функциями в Python.
"""

# ============================================================================
# 1. ОСНОВЫ ФУНКЦИЙ
# ============================================================================

"""
1.1. Определение функции

Синтаксис:
    def имя_функции(параметры):
        '''Документация функции (docstring)'''
        тело функции
        return значение  # опционально
"""


def greet():
    """
    Простейшая функция без параметров.
    Просто выводит приветствие.
    """
    print("Привет, мир!")


# Вызов функции
greet()  # Выведет: Привет, мир!


def greet_person(name):
    """
    Функция с одним параметром.
    
    Параметры:
        name (str): Имя человека для приветствия
    """
    print(f"Привет, {name}!")


greet_person("Иван")  # Выведет: Привет, Иван!


def add(a, b):
    """
    Функция с несколькими параметрами.
    
    Параметры:
        a (int/float): Первое число
        b (int/float): Второе число
    
    Возвращает:
        int/float: Сумма a и b
    """
    return a + b


result = add(5, 3)
print(f"5 + 3 = {result}")  # Выведет: 5 + 3 = 8


# ============================================================================
# 2. ПАРАМЕТРЫ И АРГУМЕНТЫ
# ============================================================================

"""
2.1. Позиционные аргументы

Аргументы передаются в том порядке, в котором определены параметры.
"""


def introduce(name, age, city):
    """Функция с позиционными параметрами"""
    return f"Меня зовут {name}, мне {age} лет, я из {city}"


# Правильный порядок аргументов
info = introduce("Анна", 25, "Москва")
print(info)  # Меня зовут Анна, мне 25 лет, я из Москва


"""
2.2. Именованные аргументы (keyword arguments)

Аргументы передаются по имени параметра. Порядок не важен!
"""

# Можно передавать в любом порядке
info2 = introduce(city="Санкт-Петербург", name="Петр", age=30)
print(info2)  # Меня зовут Петр, мне 30 лет, я из Санкт-Петербург

# Можно смешивать позиционные и именованные
info3 = introduce("Мария", city="Казань", age=28)
print(info3)  # Меня зовут Мария, мне 28 лет, я из Казань


"""
2.3. Параметры по умолчанию (default parameters)

Параметры могут иметь значения по умолчанию.
Если аргумент не передан, используется значение по умолчанию.
"""


def greet_with_default(name, greeting="Привет"):
    """
    Функция с параметром по умолчанию.
    
    Параметры:
        name (str): Имя
        greeting (str): Приветствие (по умолчанию "Привет")
    """
    return f"{greeting}, {name}!"


# Использование значения по умолчанию
print(greet_with_default("Иван"))  # Привет, Иван!

# Переопределение значения по умолчанию
print(greet_with_default("Иван", "Здравствуй"))  # Здравствуй, Иван!

# Именованный аргумент
print(greet_with_default(name="Мария", greeting="Добро пожаловать"))


"""
ВАЖНО: Параметры по умолчанию вычисляются ОДИН РАЗ при определении функции!
Не используйте изменяемые объекты (списки, словари) как значения по умолчанию!
"""


# ❌ ПЛОХО: Изменяемый объект как значение по умолчанию
def bad_function(items=[]):  # ОПАСНО!
    """Эта функция имеет скрытую ошибку!"""
    items.append("новый элемент")
    return items


# ❌ ХОРОШО: Используйте None и проверяйте внутри функции
def good_function(items=None):
    """
    Правильный способ работы с изменяемыми параметрами по умолчанию.
    
    Параметры:
        items (list, optional): Список элементов. По умолчанию None.
    """
    if items is None:
        items = []  # Создаем новый список каждый раз
    items.append("новый элемент")
    return items


print("Плохая функция:")
print(bad_function())  # ['новый элемент']
print(bad_function())  # ['новый элемент', 'новый элемент'] - ОШИБКА!

print("\nХорошая функция:")
print(good_function())  # ['новый элемент']
print(good_function())  # ['новый элемент'] - правильно!


"""
2.4. *args - произвольное количество позиционных аргументов

Позволяет функции принимать любое количество позиционных аргументов.
"""


def sum_all(*args):
    """
    Суммирует все переданные аргументы.
    
    Параметры:
        *args: Произвольное количество чисел
    
    Возвращает:
        int/float: Сумма всех аргументов
    """
    print(f"Получено аргументов: {len(args)}")
    print(f"Аргументы: {args}")  # args - это кортеж!
    return sum(args)


print(f"\nsum_all(1, 2, 3) = {sum_all(1, 2, 3)}")
print(f"sum_all(10, 20, 30, 40, 50) = {sum_all(10, 20, 30, 40, 50)}")


def print_info(title, *values):
    """
    Пример комбинации обычных параметров и *args.
    
    Параметры:
        title (str): Заголовок
        *values: Произвольное количество значений
    """
    print(f"\n{title}:")
    for i, value in enumerate(values, 1):
        print(f"  {i}. {value}")


print_info("Список покупок", "Хлеб", "Молоко", "Яйца", "Масло")


"""
2.5. **kwargs - произвольное количество именованных аргументов

Позволяет функции принимать любое количество именованных аргументов.
"""


def print_person_info(**kwargs):
    """
    Выводит информацию о человеке из именованных аргументов.
    
    Параметры:
        **kwargs: Произвольное количество именованных аргументов
    """
    print("\nИнформация о человеке:")
    for key, value in kwargs.items():
        print(f"  {key}: {value}")


print_person_info(name="Иван", age=25, city="Москва", profession="Программист")


def create_profile(name, email, **additional_info):
    """
    Пример комбинации обычных параметров и **kwargs.
    
    Параметры:
        name (str): Имя (обязательный)
        email (str): Email (обязательный)
        **additional_info: Дополнительная информация
    """
    profile = {
        "name": name,
        "email": email,
        **additional_info  # Распаковка словаря
    }
    return profile


profile = create_profile(
    "Анна",
    "anna@example.com",
    age=28,
    city="СПб",
    phone="+7-999-123-45-67"
)
print(f"\nПрофиль: {profile}")


"""
2.6. Комбинация всех типов параметров

Порядок параметров в определении функции:
1. Обычные параметры
2. *args
3. Параметры только с именованными аргументами (keyword-only)
4. **kwargs
"""


def complex_function(required, default="значение", *args, keyword_only, **kwargs):
    """
    Пример функции со всеми типами параметров.
    
    Параметры:
        required: Обязательный позиционный параметр
        default: Параметр с значением по умолчанию
        *args: Произвольные позиционные аргументы
        keyword_only: Параметр только для именованных аргументов
        **kwargs: Произвольные именованные аргументы
    """
    print(f"\nrequired = {required}")
    print(f"default = {default}")
    print(f"*args = {args}")
    print(f"keyword_only = {keyword_only}")
    print(f"**kwargs = {kwargs}")


complex_function(
    "обязательный",
    "по умолчанию",
    1, 2, 3,  # *args
    keyword_only="только именованный",
    extra1="доп1",
    extra2="доп2"  # **kwargs
)


# ============================================================================
# 3. ВОЗВРАТ ЗНАЧЕНИЙ (RETURN)
# ============================================================================

"""
3.1. Возврат одного значения
"""


def square(x):
    """Возвращает квадрат числа"""
    return x ** 2


result = square(5)
print(f"\nКвадрат 5 = {result}")  # 25


"""
3.2. Возврат нескольких значений (кортеж)
"""


def divide_and_modulo(a, b):
    """
    Возвращает результат деления и остаток.
    
    Возвращает:
        tuple: (частное, остаток)
    """
    quotient = a // b
    remainder = a % b
    return quotient, remainder  # Возвращает кортеж


q, r = divide_and_modulo(17, 5)
print(f"\n17 / 5 = {q} (остаток {r})")  # 17 / 5 = 3 (остаток 2)

# Можно получить как кортеж
result_tuple = divide_and_modulo(20, 6)
print(f"20 / 6 = {result_tuple[0]} (остаток {result_tuple[1]})")


"""
3.3. Возврат None (явный и неявный)
"""


def function_without_return():
    """Функция без return - возвращает None"""
    print("Выполняется функция")


result = function_without_return()
print(f"Результат: {result}")  # None


def function_with_explicit_none():
    """Функция с явным return None"""
    print("Выполняется функция")
    return None  # Явное возвращение None


"""
3.4. Ранний возврат (early return)
"""


def check_age(age):
    """
    Пример использования раннего возврата для упрощения логики.
    
    Параметры:
        age (int): Возраст
    
    Возвращает:
        str: Категория возраста
    """
    if age < 0:
        return "Неверный возраст"  # Ранний возврат
    
    if age < 18:
        return "Несовершеннолетний"
    
    if age < 65:
        return "Взрослый"
    
    return "Пенсионер"  # Не нужен else!


print(f"\nВозраст 15: {check_age(15)}")
print(f"Возраст 30: {check_age(30)}")
print(f"Возраст 70: {check_age(70)}")


# ============================================================================
# 4. ОБЛАСТЬ ВИДИМОСТИ (SCOPE)
# ============================================================================

"""
4.1. Локальная область видимости

Переменные, определенные внутри функции, видны только внутри функции.
"""


def local_scope_example():
    """Демонстрация локальной области видимости"""
    local_var = "Я локальная переменная"
    print(f"Внутри функции: {local_var}")


local_scope_example()
# print(local_var)  # ОШИБКА! local_var не существует вне функции


"""
4.2. Глобальная область видимости

Переменные, определенные вне функций, видны везде.
"""


global_var = "Я глобальная переменная"


def access_global():
    """Доступ к глобальной переменной (только чтение)"""
    print(f"Внутри функции: {global_var}")


access_global()


"""
4.3. Изменение глобальной переменной

Для изменения глобальной переменной нужно использовать ключевое слово global.
"""


counter = 0


def increment_counter():
    """Увеличивает глобальный счетчик"""
    global counter  # Объявляем, что используем глобальную переменную
    counter += 1
    print(f"Счетчик: {counter}")


increment_counter()  # Счетчик: 1
increment_counter()  # Счетчик: 2
increment_counter()  # Счетчик: 3


"""
4.4. Enclosing scope (область видимости вложенных функций)
"""


def outer_function():
    """Внешняя функция"""
    outer_var = "Я во внешней функции"
    
    def inner_function():
        """Внутренняя функция - имеет доступ к переменным внешней функции"""
        print(f"Внутренняя функция видит: {outer_var}")
        inner_var = "Я во внутренней функции"
        return inner_var
    
    result = inner_function()
    return result


outer_function()


"""
4.5. nonlocal - изменение переменной во внешней (но не глобальной) области
"""


def outer():
    """Внешняя функция"""
    count = 0
    
    def inner():
        """Внутренняя функция изменяет переменную внешней функции"""
        nonlocal count  # Используем переменную из внешней области
        count += 1
        return count
    
    return inner


counter_func = outer()
print(f"\nnonlocal пример:")
print(f"Вызов 1: {counter_func()}")  # 1
print(f"Вызов 2: {counter_func()}")  # 2
print(f"Вызов 3: {counter_func()}")  # 3


# ============================================================================
# 5. ЛЯМБДА-ФУНКЦИИ (АНОНИМНЫЕ ФУНКЦИИ)
# ============================================================================

"""
Лямбда-функции - это короткие анонимные функции, определенные в одну строку.

Синтаксис:
    lambda параметры: выражение
"""

# Обычная функция
def square_normal(x):
    return x ** 2


# Эквивалентная лямбда-функция
square_lambda = lambda x: x ** 2

print(f"\nОбычная функция: {square_normal(5)}")  # 25
print(f"Лямбда-функция: {square_lambda(5)}")  # 25


# Лямбда с несколькими параметрами
add_lambda = lambda a, b: a + b
print(f"Лямбда сложение: {add_lambda(3, 4)}")  # 7


# Лямбда без параметров
get_pi = lambda: 3.14159
print(f"Лямбда без параметров: {get_pi()}")  # 3.14159


"""
Использование лямбда-функций с встроенными функциями
"""

# С map() - применение функции к каждому элементу
numbers = [1, 2, 3, 4, 5]
squared = list(map(lambda x: x ** 2, numbers))
print(f"\nКвадраты чисел {numbers}: {squared}")  # [1, 4, 9, 16, 25]


# С filter() - фильтрация элементов
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
print(f"Четные числа из {numbers}: {even_numbers}")  # [2, 4]


# С sorted() - сортировка по ключу
people = [
    {"name": "Иван", "age": 30},
    {"name": "Анна", "age": 25},
    {"name": "Петр", "age": 35}
]
sorted_by_age = sorted(people, key=lambda p: p["age"])
print(f"Отсортировано по возрасту: {sorted_by_age}")


# ============================================================================
# 6. ФУНКЦИИ ВЫСШЕГО ПОРЯДКА
# ============================================================================

"""
Функции высшего порядка - это функции, которые:
    - Принимают другие функции как аргументы
    - Возвращают функции как результат
"""


def apply_operation(x, y, operation):
    """
    Функция высшего порядка - принимает функцию как параметр.
    
    Параметры:
        x, y: Числа для операции
        operation: Функция для выполнения операции
    """
    return operation(x, y)


def multiply(a, b):
    return a * b


def power(a, b):
    return a ** b


print(f"\napply_operation(5, 3, multiply) = {apply_operation(5, 3, multiply)}")  # 15
print(f"apply_operation(2, 8, power) = {apply_operation(2, 8, power)}")  # 256
print(f"apply_operation(10, 5, lambda a, b: a - b) = {apply_operation(10, 5, lambda a, b: a - b)}")  # 5


def create_multiplier(n):
    """
    Функция высшего порядка - возвращает функцию.
    
    Параметры:
        n (int): Множитель
    
    Возвращает:
        function: Функция, которая умножает на n
    """
    def multiplier(x):
        return x * n
    return multiplier


double = create_multiplier(2)
triple = create_multiplier(3)

print(f"\ndouble(5) = {double(5)}")  # 10
print(f"triple(5) = {triple(5)}")  # 15


# ============================================================================
# 7. ЗАМЫКАНИЯ (CLOSURES)
# ============================================================================

"""
Замыкание - это функция, которая запоминает значения из внешней области видимости,
даже после того, как внешняя функция завершила выполнение.
"""


def make_counter(start=0):
    """
    Создает счетчик с замыканием.
    
    Параметры:
        start (int): Начальное значение счетчика
    
    Возвращает:
        function: Функция счетчика
    """
    count = start  # Переменная из внешней области
    
    def counter():
        nonlocal count
        count += 1
        return count
    
    return counter


counter1 = make_counter(0)
counter2 = make_counter(100)

print(f"\nЗамыкания:")
print(f"counter1: {counter1()}, {counter1()}, {counter1()}")  # 1, 2, 3
print(f"counter2: {counter2()}, {counter2()}")  # 101, 102


def make_power(exponent):
    """
    Создает функцию возведения в степень через замыкание.
    
    Параметры:
        exponent (int): Степень
    
    Возвращает:
        function: Функция возведения в степень
    """
    def power(base):
        return base ** exponent
    return power


square_func = make_power(2)
cube_func = make_power(3)

print(f"\nsquare_func(5) = {square_func(5)}")  # 25
print(f"cube_func(3) = {cube_func(3)}")  # 27


# ============================================================================
# 8. ДЕКОРАТОРЫ
# ============================================================================

"""
Декоратор - это функция, которая принимает функцию и возвращает новую функцию,
добавляя дополнительное поведение.
"""


def my_decorator(func):
    """
    Простой декоратор, который выводит сообщения до и после вызова функции.
    
    Параметры:
        func: Функция для декорирования
    
    Возвращает:
        function: Обернутая функция
    """
    def wrapper(*args, **kwargs):
        print(f"Вызывается функция {func.__name__}")
        result = func(*args, **kwargs)
        print(f"Функция {func.__name__} завершена")
        return result
    return wrapper


@my_decorator
def say_hello(name):
    """Простая функция с декоратором"""
    print(f"Привет, {name}!")


say_hello("Иван")


"""
Декоратор с параметрами
"""


def repeat(times):
    """
    Декоратор, который повторяет выполнение функции заданное количество раз.
    
    Параметры:
        times (int): Количество повторений
    """
    def decorator(func):
        def wrapper(*args, **kwargs):
            results = []
            for _ in range(times):
                result = func(*args, **kwargs)
                results.append(result)
            return results
        return wrapper
    return decorator


@repeat(times=3)
def get_random_number():
    """Функция, которая возвращает случайное число"""
    import random
    return random.randint(1, 10)


print(f"\nПовторение функции: {get_random_number()}")


"""
Встроенные декораторы Python
"""


class Calculator:
    """Класс с различными типами методов"""
    
    @staticmethod
    def add(a, b):
        """Статический метод - не требует экземпляра класса"""
        return a + b
    
    @classmethod
    def multiply(cls, a, b):
        """Метод класса - получает класс как первый аргумент"""
        return a * b
    
    @property
    def pi(self):
        """Свойство - доступ как к атрибуту"""
        return 3.14159


print(f"\nСтатический метод: {Calculator.add(5, 3)}")  # 8
print(f"Метод класса: {Calculator.multiply(4, 6)}")  # 24

calc = Calculator()
print(f"Свойство: {calc.pi}")  # 3.14159


# ============================================================================
# 9. РЕКУРСИЯ
# ============================================================================

"""
Рекурсия - это когда функция вызывает саму себя.

ВАЖНО: Рекурсия должна иметь условие выхода (base case), иначе будет бесконечный цикл!
"""


def factorial(n):
    """
    Вычисляет факториал числа рекурсивно.
    
    Параметры:
        n (int): Число для вычисления факториала
    
    Возвращает:
        int: Факториал числа n
    """
    # Базовый случай (условие выхода)
    if n <= 1:
        return 1
    # Рекурсивный случай
    return n * factorial(n - 1)


print(f"\nФакториал 5 = {factorial(5)}")  # 120


def fibonacci(n):
    """
    Вычисляет n-е число Фибоначчи рекурсивно.
    
    Параметры:
        n (int): Порядковый номер числа
    
    Возвращает:
        int: n-е число Фибоначчи
    """
    if n <= 0:
        return 0
    if n == 1:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)


print(f"Число Фибоначчи (7) = {fibonacci(7)}")  # 13


def countdown(n):
    """Обратный отсчет с помощью рекурсии"""
    if n <= 0:
        print("Пуск!")
        return
    print(n)
    countdown(n - 1)


print("\nОбратный отсчет:")
countdown(5)


"""
Мемоизация для оптимизации рекурсии
"""


def fibonacci_memoized(n, memo={}):
    """
    Оптимизированная версия Фибоначчи с мемоизацией.
    
    Параметры:
        n (int): Порядковый номер числа
        memo (dict): Словарь для кэширования результатов
    
    Возвращает:
        int: n-е число Фибоначчи
    """
    if n in memo:
        return memo[n]
    if n <= 0:
        return 0
    if n == 1:
        return 1
    memo[n] = fibonacci_memoized(n - 1, memo) + fibonacci_memoized(n - 2, memo)
    return memo[n]


print(f"\nОптимизированный Фибоначчи (30) = {fibonacci_memoized(30)}")


# ============================================================================
# 10. ГЕНЕРАТОРЫ
# ============================================================================

"""
Генератор - это функция, которая возвращает итератор.
Вместо return используется yield.
"""


def simple_generator():
    """Простой генератор"""
    yield 1
    yield 2
    yield 3


gen = simple_generator()
print(f"\nГенератор:")
print(f"next(gen) = {next(gen)}")  # 1
print(f"next(gen) = {next(gen)}")  # 2
print(f"next(gen) = {next(gen)}")  # 3


def countdown_generator(n):
    """Генератор обратного отсчета"""
    while n > 0:
        yield n
        n -= 1


print("\nГенератор обратного отсчета:")
for num in countdown_generator(5):
    print(num)


def fibonacci_generator():
    """Генератор чисел Фибоначчи"""
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b


fib_gen = fibonacci_generator()
print("\nПервые 10 чисел Фибоначчи:")
for i, num in enumerate(fib_gen):
    if i >= 10:
        break
    print(num, end=" ")
print()


"""
Генераторные выражения (generator expressions)

Похожи на list comprehensions, но возвращают генератор вместо списка.
"""

# List comprehension - создает список в памяти
squares_list = [x ** 2 for x in range(10)]
print(f"\nСписок квадратов: {squares_list}")

# Generator expression - создает генератор (ленивое вычисление)
squares_gen = (x ** 2 for x in range(10))
print(f"Генератор квадратов: {list(squares_gen)}")


# ============================================================================
# 11. АННОТАЦИИ ТИПОВ (TYPE HINTS)
# ============================================================================

"""
Аннотации типов помогают документировать код и использовать инструменты
статической проверки типов (например, mypy).
"""


def add_typed(a: int, b: int) -> int:
    """
    Функция с аннотациями типов.
    
    Параметры:
        a: Первое число (int)
        b: Второе число (int)
    
    Возвращает:
        int: Сумма a и b
    """
    return a + b


def process_data(data: list[str], count: int = 10) -> dict[str, int]:
    """
    Функция с более сложными аннотациями типов.
    
    Параметры:
        data: Список строк
        count: Количество элементов (по умолчанию 10)
    
    Возвращает:
        dict: Словарь со статистикой
    """
    return {
        "total": len(data),
        "processed": min(count, len(data))
    }


from typing import Optional, Union, Callable


def find_item(items: list[str], target: str) -> Optional[str]:
    """
    Функция с Optional - возвращает str или None.
    
    Параметры:
        items: Список строк
        target: Искомый элемент
    
    Возвращает:
        Optional[str]: Найденный элемент или None
    """
    return target if target in items else None


def process_number(value: Union[int, float]) -> float:
    """
    Функция с Union - принимает int или float.
    
    Параметры:
        value: Число (int или float)
    
    Возвращает:
        float: Результат обработки
    """
    return float(value) * 1.5


def apply_function(func: Callable[[int, int], int], a: int, b: int) -> int:
    """
    Функция, принимающая другую функцию как параметр.
    
    Параметры:
        func: Функция, принимающая два int и возвращающая int
        a: Первое число
        b: Второе число
    
    Возвращает:
        int: Результат применения функции
    """
    return func(a, b)


# ============================================================================
# 12. ДОКУМЕНТАЦИЯ ФУНКЦИЙ (DOCSTRINGS)
# ============================================================================

"""
Docstring - это строка документации функции.
Используется для описания назначения, параметров и возвращаемых значений.
"""


def well_documented_function(name: str, age: int, city: str = "Москва") -> str:
    """
    Создает информационную строку о человеке.
    
    Эта функция принимает информацию о человеке и форматирует её
    в читаемую строку. Используется для создания профилей пользователей.
    
    Параметры:
        name (str): Имя человека. Не может быть пустой строкой.
        age (int): Возраст человека. Должен быть положительным числом.
        city (str, optional): Город проживания. По умолчанию "Москва".
    
    Возвращает:
        str: Отформатированная строка с информацией о человеке.
            Формат: "Имя: {name}, Возраст: {age}, Город: {city}"
    
    Исключения:
        ValueError: Вызывается, если name пустая строка или age отрицательное.
    
    Примеры:
        >>> well_documented_function("Иван", 25)
        'Имя: Иван, Возраст: 25, Город: Москва'
        
        >>> well_documented_function("Анна", 30, "СПб")
        'Имя: Анна, Возраст: 30, Город: СПб'
    
    Примечания:
        - Функция не проверяет корректность данных, только форматирует их
        - Для валидации используйте отдельные функции проверки
    """
    if not name:
        raise ValueError("Имя не может быть пустым")
    if age < 0:
        raise ValueError("Возраст не может быть отрицательным")
    
    return f"Имя: {name}, Возраст: {age}, Город: {city}"


# Доступ к docstring
print(f"\nДокументация функции:")
print(well_documented_function.__doc__)


# ============================================================================
# 13. ВСТРОЕННЫЕ ФУНКЦИИ PYTHON
# ============================================================================

"""
Python предоставляет множество встроенных функций (built-in functions).
Вот некоторые из наиболее полезных:
"""

# len() - длина последовательности
print(f"\nlen('Привет') = {len('Привет')}")  # 6
print(f"len([1, 2, 3, 4, 5]) = {len([1, 2, 3, 4, 5])}")  # 5

# abs() - абсолютное значение
print(f"abs(-15) = {abs(-15)}")  # 15

# min() и max() - минимум и максимум
print(f"min(5, 2, 8, 1) = {min(5, 2, 8, 1)}")  # 1
print(f"max(5, 2, 8, 1) = {max(5, 2, 8, 1)}")  # 8

# sum() - сумма элементов
print(f"sum([1, 2, 3, 4, 5]) = {sum([1, 2, 3, 4, 5])}")  # 15

# round() - округление
print(f"round(3.14159, 2) = {round(3.14159, 2)}")  # 3.14

# sorted() - сортировка
print(f"sorted([3, 1, 4, 1, 5, 9, 2, 6]) = {sorted([3, 1, 4, 1, 5, 9, 2, 6])}")

# enumerate() - нумерация элементов
print("\nenumerate:")
for i, value in enumerate(['a', 'b', 'c'], start=1):
    print(f"  {i}. {value}")

# zip() - объединение последовательностей
names = ['Иван', 'Анна', 'Петр']
ages = [25, 30, 35]
print("\nzip:")
for name, age in zip(names, ages):
    print(f"  {name}: {age} лет")

# all() и any() - проверка всех/любого элемента
print(f"\nall([True, True, True]) = {all([True, True, True])}")  # True
print(f"any([False, False, True]) = {any([False, False, True])}")  # True

# isinstance() - проверка типа
print(f"isinstance(5, int) = {isinstance(5, int)}")  # True
print(f"isinstance('hello', str) = {isinstance('hello', str)}")  # True

# ============================================================================
# 14. ПРАКТИЧЕСКИЕ ПРИМЕРЫ
# ============================================================================

"""
14.1. Функция для валидации email
"""


def is_valid_email(email: str) -> bool:
    """
    Проверяет, является ли строка валидным email адресом.
    
    Параметры:
        email (str): Email адрес для проверки
    
    Возвращает:
        bool: True если email валиден, False иначе
    """
    if not email or '@' not in email:
        return False
    
    parts = email.split('@')
    if len(parts) != 2:
        return False
    
    local, domain = parts
    if not local or not domain:
        return False
    
    if '.' not in domain:
        return False
    
    return True


print(f"\nВалидация email:")
print(f"test@example.com: {is_valid_email('test@example.com')}")  # True
print(f"invalid-email: {is_valid_email('invalid-email')}")  # False


"""
14.2. Функция для обработки списка с фильтрацией и преобразованием
"""


def process_numbers(numbers: list[int], 
                   filter_func: Callable[[int], bool] = None,
                   transform_func: Callable[[int], int] = None) -> list[int]:
    """
    Обрабатывает список чисел: фильтрует и преобразует.
    
    Параметры:
        numbers: Список чисел для обработки
        filter_func: Функция фильтрации (опционально)
        transform_func: Функция преобразования (опционально)
    
    Возвращает:
        list: Обработанный список
    """
    result = numbers
    
    if filter_func:
        result = [n for n in result if filter_func(n)]
    
    if transform_func:
        result = [transform_func(n) for n in result]
    
    return result


numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even_squared = process_numbers(
    numbers,
    filter_func=lambda x: x % 2 == 0,
    transform_func=lambda x: x ** 2
)
print(f"\nЧетные числа в квадрате: {even_squared}")  # [4, 16, 36, 64, 100]


"""
14.3. Функция-декоратор для измерения времени выполнения
"""


import time
from functools import wraps


def timing_decorator(func):
    """
    Декоратор для измерения времени выполнения функции.
    
    Параметры:
        func: Функция для измерения
    
    Возвращает:
        function: Обернутая функция с измерением времени
    """
    @wraps(func)  # Сохраняет метаданные оригинальной функции
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        print(f"Функция {func.__name__} выполнилась за {end_time - start_time:.4f} секунд")
        return result
    return wrapper


@timing_decorator
def slow_function():
    """Функция, которая что-то делает медленно"""
    time.sleep(0.1)
    return "Готово"


slow_function()


# ============================================================================
# ГЛАВНАЯ ФУНКЦИЯ
# ============================================================================

if __name__ == "__main__":
    """
    Демонстрация всех концепций работы с функциями в Python.
    """
    print("\n" + "=" * 70)
    print("ПОЛНОЕ РУКОВОДСТВО ПО ФУНКЦИЯМ В PYTHON")
    print("=" * 70)
    print("""
    Этот файл содержит примеры всех основных концепций работы с функциями:
    
    1. Основы функций (определение, вызов)
    2. Параметры и аргументы (позиционные, именованные, по умолчанию)
    3. *args и **kwargs
    4. Возврат значений (return)
    5. Область видимости (scope)
    6. Лямбда-функции
    7. Функции высшего порядка
    8. Замыкания
    9. Декораторы
    10. Рекурсия
    11. Генераторы
    12. Аннотации типов
    13. Документация функций
    14. Встроенные функции Python
    15. Практические примеры
    
    Изучайте примеры последовательно и экспериментируйте с кодом!
    """)
    print("=" * 70)
