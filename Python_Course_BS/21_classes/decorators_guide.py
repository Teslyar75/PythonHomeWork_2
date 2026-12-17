# Декораторы — @decorator
# =======================
# Запуск: python decorators_guide.py
#
# Декоратор — это функция, которая принимает другую функцию,
# «оборачивает» её дополнительным поведением и возвращает результат обёртки.
# Синтаксис с @ — просто красивая запись такой обёртки.
#
#   @my_decorator          |   то же самое, что:
#   def hello():           |   def hello():
#       ...                |       ...
#                          |   hello = my_decorator(hello)
#
# Ты уже встречал декораторы в классах: @staticmethod, @classmethod, @property.
# Здесь разберёмся, как они устроены изнутри и как писать свои.

import functools
import time

# ============================================================
# 1) Фундамент: функции — это объекты
# ============================================================
# В Python функцию можно положить в переменную, передать аргументом,
# вернуть из другой функции. Без этого декораторы были бы невозможны.


def shout(text: str) -> str:
    return text.upper() + "!"


def whisper(text: str) -> str:
    return text.lower() + "..."


# Кладём функцию в переменную (без скобок — НЕ вызываем, а ссылаемся):
speak = shout
print(speak("привет"))  # ПРИВЕТ!

# Передаём функцию как аргумент:
def greet(style_func) -> str:
    return style_func("добро пожаловать")


print(greet(shout))    # ДОБРО ПОЖАЛОВАТЬ!
print(greet(whisper))  # добро пожаловать...

# ============================================================
# 2) Фундамент: вложенные функции и замыкания
# ============================================================
# Функция может быть объявлена внутри другой функции и «помнить»
# переменные внешней функции даже после её завершения. Это замыкание.


def make_multiplier(factor: int):
    def multiply(x: int) -> int:
        return x * factor  # multiply «помнит» factor из внешней функции
    return multiply        # возвращаем саму функцию, не результат


double = make_multiplier(2)
triple = make_multiplier(3)
print(double(10))  # 20
print(triple(10))  # 30

# ============================================================
# 3) Первый декоратор — вручную, без @
# ============================================================


def announce(func):
    """Декоратор: печатает сообщения до и после вызова func."""
    def wrapper():
        print(f"--> вызываю {func.__name__}")
        func()
        print(f"<-- {func.__name__} завершилась")
    return wrapper


def say_hello():
    print("Привет!")


# Оборачиваем вручную — именно это делает символ @ за кадром:
say_hello = announce(say_hello)
say_hello()
# --> вызываю say_hello
# Привет!
# <-- say_hello завершилась

# ============================================================
# 4) То же самое, но с синтаксисом @
# ============================================================


@announce
def say_goodbye():
    print("Пока!")


say_goodbye()
# --> вызываю say_goodbye
# Пока!
# <-- say_goodbye завершилась

# ============================================================
# 5) Универсальный декоратор: *args, **kwargs и возврат значения
# ============================================================
# Проблема: wrapper() из примера выше не принимает аргументы и
# теряет возвращаемое значение. Решение — *args/**kwargs и return.


def log_call(func):
    @functools.wraps(func)  # см. раздел 6 — зачем это нужно
    def wrapper(*args, **kwargs):
        print(f"вызов {func.__name__} с args={args}, kwargs={kwargs}")
        result = func(*args, **kwargs)   # передаём аргументы дальше
        print(f"{func.__name__} вернула {result!r}")
        return result                    # не теряем результат!
    return wrapper


@log_call
def add(a: int, b: int) -> int:
    return a + b


total = add(2, 3)
# вызов add с args=(2, 3), kwargs={}
# add вернула 5
print(total)  # 5

# ============================================================
# 6) functools.wraps — сохраняем «личность» функции
# ============================================================
# Без @functools.wraps обёртка подменяет имя и докстроку функции:
# func.__name__ становится 'wrapper', а это ломает отладку и help().


def bad_decorator(func):
    def wrapper(*args, **kwargs):  # без @functools.wraps
        return func(*args, **kwargs)
    return wrapper


def good_decorator(func):
    @functools.wraps(func)         # копирует __name__, __doc__ и т.д.
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper


@bad_decorator
def func_a():
    """Докстрока A."""


@good_decorator
def func_b():
    """Докстрока B."""


print(func_a.__name__)  # wrapper   <- личность потеряна
print(func_b.__name__)  # func_b    <- личность сохранена
print(func_b.__doc__)   # Докстрока B.

# Правило: ВСЕГДА используй @functools.wraps в своих декораторах.

# ============================================================
# 7) Практичный пример: замер времени работы
# ============================================================


def timer(func):
    """Печатает, сколько времени выполнялась функция."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"{func.__name__} выполнилась за {elapsed:.4f} сек")
        return result
    return wrapper


@timer
def slow_sum(n: int) -> int:
    return sum(range(n))


slow_sum(1_000_000)  # slow_sum выполнилась за 0.0xxx сек

# ============================================================
# 8) Декоратор с аргументами — фабрика декораторов
# ============================================================
# Хотим писать @repeat(times=3). Это ТРИ уровня вложенности:
#   repeat(times=3)  -> возвращает декоратор
#   декоратор(func)  -> возвращает wrapper
#   wrapper(...)     -> вызывает func нужное число раз


def repeat(times: int):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            result = None
            for _ in range(times):
                result = func(*args, **kwargs)
            return result
        return wrapper
    return decorator


@repeat(times=3)
def knock():
    print("Тук-тук!")


knock()
# Тук-тук!
# Тук-тук!
# Тук-тук!

# ============================================================
# 9) Несколько декораторов на одной функции
# ============================================================
# Применяются СНИЗУ ВВЕРХ: сначала ближний к функции, потом верхний.
#
#   @timer
#   @log_call
#   def f(): ...
#
# эквивалентно: f = timer(log_call(f))


@timer
@log_call
def multiply(a: int, b: int) -> int:
    return a * b


multiply(6, 7)
# вызов multiply с args=(6, 7), kwargs={}   <- log_call (внутренний)
# multiply вернула 42
# multiply выполнилась за 0.000x сек        <- timer (внешний)

# ============================================================
# 10) Декоратор с состоянием: счётчик вызовов
# ============================================================
# Обёртка может хранить данные между вызовами — например, в своём атрибуте.


def count_calls(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.calls += 1
        print(f"{func.__name__}: вызов №{wrapper.calls}")
        return func(*args, **kwargs)
    wrapper.calls = 0  # атрибут-счётчик на самой функции-обёртке
    return wrapper


@count_calls
def ping():
    return "pong"


ping()  # ping: вызов №1
ping()  # ping: вызов №2
print(ping.calls)  # 2

# ============================================================
# 11) Готовые декораторы из стандартной библиотеки
# ============================================================
# Не всё нужно писать самому — многое уже есть:
#
#   @staticmethod, @classmethod, @property — уже знакомы из классов
#   @functools.wraps      — сохранить метаданные (использовали выше)
#   @functools.lru_cache  — кэширование результатов (мемоизация)
#   @functools.cache      — то же, без ограничения размера (Python 3.9+)


@functools.lru_cache(maxsize=None)
def fib(n: int) -> int:
    """Числа Фибоначчи. Без кэша — экспоненциально медленно."""
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)


print(fib(35))  # мгновенно благодаря кэшу; без него — секунды ожидания
print(fib.cache_info())  # статистика: попадания/промахи кэша

# ============================================================
# 12) Реалистичный пример: проверка доступа
# ============================================================
# Типичный паттерн из веб-фреймворков (Flask, Django): @login_required.

current_user = {"name": "boris", "is_admin": False}


def admin_required(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        if not current_user["is_admin"]:
            print(f"Отказано: {current_user['name']} не админ")
            return None
        return func(*args, **kwargs)
    return wrapper


@admin_required
def delete_database():
    print("База удалена!")


delete_database()  # Отказано: boris не админ

current_user["is_admin"] = True
delete_database()  # База удалена!

# ============================================================
# Итого
# ============================================================
# 1. Декоратор = функция, принимающая функцию и возвращающая обёртку.
# 2. @decorator — сахар для func = decorator(func).
# 3. Обёртка должна принимать *args/**kwargs и возвращать result.
# 4. Всегда добавляй @functools.wraps(func) к обёртке.
# 5. Декоратор с аргументами — это фабрика (три уровня вложенности).
# 6. Несколько декораторов применяются снизу вверх.
# 7. Типичные применения: логирование, замер времени, кэширование,
#    проверка прав, повтор при ошибке, валидация аргументов.
