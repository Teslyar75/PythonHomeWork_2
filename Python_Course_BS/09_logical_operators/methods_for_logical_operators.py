# Логические операторы в Python
# Примеры с комментариями
# and, or, not — работают с truthy/falsy значениями, поддерживают short-circuit evaluation.

# ============================================================
# ОСНОВНЫЕ ОПЕРАТОРЫ
# ============================================================
# and — И (оба истинны)
# or  — ИЛИ (хотя бы один истинен)
# not — НЕ (инверсия)

# and — True только если оба True
print(True and True)   # True
print(True and False)  # False
print(False and True)  # False
print(False and False) # False

# or — True если хотя бы один True
print(True or True)    # True
print(True or False)   # True
print(False or True)   # True
print(False or False)  # False

# not — инверсия
print(not True)   # False
print(not False)  # True
print(not 0)      # True
print(not "")     # True

# ============================================================
# ПРИОРИТЕТ: not > and > or
# ============================================================
# not выполняется первым, затем and, затем or
# Скобки меняют порядок: (a or b) and c

print(not True or False)       # False — not True = False, False or False = False
print(not False and True)       # True  — not False = True, True and True = True
print(True or False and False) # True  — and первым: False and False = False, True or False = True

# ============================================================
# FALSY И TRUTHY
# ============================================================
# Falsy (ложные): False, None, 0, 0.0, "", [], {}, (), set()
# Всё остальное — truthy

print(bool(False))  # False
print(bool(None))   # False
print(bool(0))      # False
print(bool(""))     # False
print(bool([]))     # False
print(bool({}))     # False
print(bool(()))     # False

print(bool(1))      # True
print(bool("hi"))   # True
print(bool([1, 2])) # True
print(bool(-1))     # True — любое ненулевое число
print(bool(" "))    # True — пробел не пустая строка

# ============================================================
# КОРОТКОЕ ЗАМЫКАНИЕ (Short-circuit)
# ============================================================
# Short-circuit operator — оператор, который НЕ вычисляет правую часть,
# если результат уже определён по левой. Только and и or поддерживают это.
#
# and: если левый операнд falsy — правый НЕ вычисляется (результат уже False)
# or:  если левый операнд truthy — правый НЕ вычисляется (результат уже True)
#
# Зачем: 1) Производительность — не вызывать лишний код
#        2) Безопасность — не обращаться к атрибуту None: obj and obj.value
#        3) Удобные идиомы: name = input or "Гость"

def side_effect():
    print("вызвано")
    return True

True or side_effect()   # side_effect не вызывается
False and side_effect() # side_effect не вызывается
True and side_effect()  # вызвано — оба должны быть проверены
False or side_effect()  # вызвано

# Безопасность — без short-circuit была бы ошибка при obj = None
obj = None
# result = obj.value  # AttributeError!
result = obj and obj.value  # None — obj falsy, obj.value не вызывается
print(result)

# Значение по умолчанию — второй операнд только если первый falsy
user_input = ""
display_name = user_input or "Гость"
print(display_name)  # "Гость"

# Дополнительные примеры short-circuit можно добавить ниже:

# ============================================================
# ВОЗВРАЩАЕМОЕ ЗНАЧЕНИЕ
# ============================================================
# and, or возвращают последнее вычисленное значение, а не обязательно True/False

# and — первое falsy или последнее
print(1 and 2 and 3)   # 3 — все truthy, возвращается последнее
print(1 and 0 and 3)   # 0 — первое falsy останавливает
print("" and "hello")  # "" — пустая строка falsy

# or — первое truthy или последнее
print(0 or 0 or 3)     # 3
print(1 or 99)         # 1 — первое truthy
print("" or "default") # "default" — часто для значений по умолчанию
print([] or [1, 2, 3]) # [1, 2, 3]
print(None or "fallback") # "fallback"

# ============================================================
# АНАЛИЗ: my_list and print() — ПОЧЕМУ ВОЗВРАЩАЕТ False
# ============================================================
# Пример: my_list = [1, 2]; print(bool(my_list and print("List is not empty")))
#
# Шаг 1: my_list = [1, 2] — truthy, поэтому правый операнд and ВЫЧИСЛЯЕТСЯ
# Шаг 2: print("List is not empty") — выполняется, печатает строку
# Шаг 3: print() ВСЕГДА возвращает None (ничего не возвращает явно)
# Шаг 4: my_list and None → возвращается последнее вычисленное значение = None
# Шаг 5: bool(None) → False
#
# Вывод: "List is not empty" и затем False
# Причина: print() возвращает None, а and возвращает последнее значение — None (falsy)

my_list = [1, 2]
print(bool(my_list and print("List is not empty")))  # List is not empty, затем False

# Как получить True? — правый операнд and должен быть truthy
# Вариант 1: (print(...) or True) — print возвращает None, None or True = True
print(bool(my_list and (print("List is not empty") or True)))  # List is not empty, True

# Вариант 2: заменить print на truthy значение
print(bool(my_list and "List is not empty"))  # True (без вывода сообщения)

# Вариант 3: только проверка списка — проще и понятнее
print(bool(my_list))  # True

# Пустой список — short-circuit срабатывает, print не вызывается
my_list = []
print(bool(my_list and print("List is not empty")))  # False (print не вызывается!)

# ============================================================
# ПРАКТИЧЕСКИЕ ПРИМЕРЫ
# ============================================================

# Значение по умолчанию
name = "" or "Гость"
print(name)  # "Гость"
name = "Anna" or "Гость"
print(name)  # "Anna"

# Безопасный доступ (если obj может быть None)
obj = None
# value = obj.value  # AttributeError
value = obj and obj.value  # None — obj falsy, второй не вычисляется
print(value)

obj = {"value": 42}
value = obj and obj.get("value")
print(value)  # 42

# Проверка нескольких условий
age = 20
has_ticket = True
if age >= 18 and has_ticket:
    print("Вход разрешён")

# Проверка вхождения с запасным вариантом
items = [1, 2, 3]
x = 5
found = (x in items) or "не найдено"
print(found)  # "не найдено"

# Комбинация с not
logged_in = False
if not logged_in:
    print("Войдите в систему")

# Пустая проверка
data = []
if not data:
    print("Список пуст")

# ============================================================
# СРАВНЕНИЕ С & | (побитовые)
# ============================================================
# and, or — логические, для условий
# &, | — побитовые И, ИЛИ (для целых чисел)
# Для bool: and/or и &/| дают похожий результат, но приоритет разный

print(True & False)   # False — побитовое
print(True and False) # False — логическое
print(2 | 4)          # 6 — побитовое ИЛИ (010 | 100 = 110)
# Для условий всегда используйте and, or

# ============================================================
# ТАБЛИЦА ИСТИННОСТИ
# ============================================================
# a     | b     | a and b | a or b | not a
# ------|-------|---------|--------|------
# True  | True  | True    | True   | False
# True  | False | False   | True   | False
# False | True  | False   | True   | True
# False | False | False   | False  | True
