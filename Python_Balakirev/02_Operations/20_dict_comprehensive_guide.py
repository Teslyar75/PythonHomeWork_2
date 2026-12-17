"""
ПОЛНОЕ РУКОВОДСТВО ПО СЛОВАРЯМ (DICTIONARIES) В PYTHON

Словарь (dict) - это изменяемая коллекция пар "ключ: значение".
Ключи должны быть неизменяемыми типами (строки, числа, кортежи).
Значения могут быть любого типа.

ОСНОВНЫЕ ХАРАКТЕРИСТИКИ:
✓ Неупорядоченные (до Python 3.7), упорядоченные (с Python 3.7+)
✓ Изменяемые (mutable)
✓ Ключи уникальны
✓ Быстрый доступ по ключу O(1)
✓ Не поддерживают индексацию по числовым индексам

АВТОР: Учебный материал по Python
"""

rasdelitel = "─" * 70
print(rasdelitel)
print("ПОЛНОЕ РУКОВОДСТВО ПО СЛОВАРЯМ В PYTHON")
print(rasdelitel)


# ============================================================================
# ЧАСТЬ 1: СОЗДАНИЕ СЛОВАРЕЙ
# ============================================================================

print("\n" + rasdelitel)
print("ЧАСТЬ 1: СОЗДАНИЕ СЛОВАРЕЙ")
print(rasdelitel)

# Способ 1: Литерал словаря (фигурные скобки)
print("\n1. СОЗДАНИЕ ЧЕРЕЗ ЛИТЕРАЛ {}")
print(rasdelitel)

# Простой словарь
student = {
    "name": "Иван",
    "age": 20,
    "course": 2
}
print(f"Словарь student: {student}")

# Словарь с разными типами значений
mixed_dict = {
    "string": "текст",
    "number": 42,
    "float": 3.14,
    "boolean": True,
    "list": [1, 2, 3],
    "nested_dict": {"key": "value"}
}
print(f"\nСловарь с разными типами: {mixed_dict}")

# Пустой словарь
empty_dict = {}
print(f"\nПустой словарь: {empty_dict}")
print(f"Тип: {type(empty_dict)}")


# Способ 2: Конструктор dict()
print("\n2. СОЗДАНИЕ ЧЕРЕЗ dict()")
print(rasdelitel)

# dict() с именованными аргументами
user = dict(name="Мария", age=25, city="Москва")
print(f"dict(name='Мария', age=25): {user}")

# dict() со списком кортежей
pairs = [("a", 1), ("b", 2), ("c", 3)]
dict_from_pairs = dict(pairs)
print(f"\ndict([('a', 1), ('b', 2), ('c', 3)]): {dict_from_pairs}")

# dict() с zip() - объединение двух списков
keys = ["x", "y", "z"]
values = [10, 20, 30]
dict_from_zip = dict(zip(keys, values))
print(f"\ndict(zip(['x', 'y', 'z'], [10, 20, 30])): {dict_from_zip}")


# Способ 3: Dict comprehension (генератор словаря)
print("\n3. СОЗДАНИЕ ЧЕРЕЗ DICT COMPREHENSION")
print(rasdelitel)

# Простой генератор словаря
squares = {x: x**2 for x in range(1, 6)}
print(f"Квадраты чисел: {squares}")

# С условием
even_squares = {x: x**2 for x in range(1, 11) if x % 2 == 0}
print(f"\nКвадраты четных чисел: {even_squares}")

# Преобразование списка в словарь
words = ["apple", "banana", "cherry"]
word_lengths = {word: len(word) for word in words}
print(f"\nДлины слов: {word_lengths}")


# ============================================================================
# ЧАСТЬ 2: ДОСТУП К ЭЛЕМЕНТАМ
# ============================================================================

print("\n" + rasdelitel)
print("ЧАСТЬ 2: ДОСТУП К ЭЛЕМЕНТАМ СЛОВАРЯ")
print(rasdelitel)

person = {
    "name": "Петр",
    "age": 30,
    "city": "Казань",
    "profession": "инженер"
}

print(f"\nСловарь person: {person}")

# Способ 1: Доступ через квадратные скобки []
print("\n1. ДОСТУП ЧЕРЕЗ []")
print(rasdelitel)

name = person["name"]
print(f"person['name'] = {name}")

age = person["age"]
print(f"person['age'] = {age}")

# ⚠️ ВНИМАНИЕ: Если ключа нет, будет KeyError
try:
    email = person["email"]  # Ключа нет!
except KeyError as e:
    print(f"\nОшибка при person['email']: KeyError - {e}")


# Способ 2: Метод get() - безопасный доступ
print("\n2. ДОСТУП ЧЕРЕЗ get() - БЕЗОПАСНЫЙ СПОСОБ")
print(rasdelitel)

# get() с ключом, который существует
city = person.get("city")
print(f"person.get('city') = {city}")

# get() с ключом, которого нет - возвращает None
email = person.get("email")
print(f"person.get('email') = {email}  # None, так как ключа нет")

# get() с значением по умолчанию
email = person.get("email", "не указан")
print(f"person.get('email', 'не указан') = {email}")

# get() с числовым значением по умолчанию
salary = person.get("salary", 0)
print(f"person.get('salary', 0) = {salary}")


# Способ 3: Метод setdefault() - получить значение или установить по умолчанию
print("\n3. МЕТОД setdefault()")
print(rasdelitel)

# Если ключ существует - возвращает значение
name = person.setdefault("name", "Неизвестно")
print(f"person.setdefault('name', 'Неизвестно') = {name}")

# Если ключа нет - устанавливает значение по умолчанию и возвращает его
phone = person.setdefault("phone", "+7-XXX-XXX-XX-XX")
print(f"person.setdefault('phone', '+7-XXX-XXX-XX-XX') = {phone}")
print(f"Теперь словарь: {person}")


# ============================================================================
# ЧАСТЬ 3: ИЗМЕНЕНИЕ СЛОВАРЯ
# ============================================================================

print("\n" + rasdelitel)
print("ЧАСТЬ 3: ИЗМЕНЕНИЕ СЛОВАРЯ")
print(rasdelitel)

book = {
    "title": "Python для начинающих",
    "author": "Иванов",
    "pages": 300
}

print(f"\nИсходный словарь: {book}")

# Изменение существующего значения
print("\n1. ИЗМЕНЕНИЕ СУЩЕСТВУЮЩЕГО ЗНАЧЕНИЯ")
print(rasdelitel)

book["pages"] = 350  # Изменяем количество страниц
print(f"После book['pages'] = 350: {book}")

book["author"] = "Петров"  # Изменяем автора
print(f"После book['author'] = 'Петров': {book}")


# Добавление нового элемента
print("\n2. ДОБАВЛЕНИЕ НОВОГО ЭЛЕМЕНТА")
print(rasdelitel)

book["year"] = 2024  # Добавляем новый ключ
print(f"После book['year'] = 2024: {book}")

book["price"] = 1500  # Добавляем цену
print(f"После book['price'] = 1500: {book}")


# Метод update() - обновление несколькими значениями сразу
print("\n3. МЕТОД update() - МАССОВОЕ ОБНОВЛЕНИЕ")
print(rasdelitel)

book.update({
    "publisher": "Издательство",
    "language": "русский",
    "isbn": "978-5-XXX-XXXXX-X"
})
print(f"После update(): {book}")

# update() можно вызывать с другим словарем или списком кортежей
book.update([("edition", 2), ("format", "твердый переплет")])
print(f"После update() со списком кортежей: {book}")


# ============================================================================
# ЧАСТЬ 4: УДАЛЕНИЕ ЭЛЕМЕНТОВ
# ============================================================================

print("\n" + rasdelitel)
print("ЧАСТЬ 4: УДАЛЕНИЕ ЭЛЕМЕНТОВ")
print(rasdelitel)

data = {
    "a": 1,
    "b": 2,
    "c": 3,
    "d": 4,
    "e": 5
}

print(f"\nИсходный словарь: {data}")

# Способ 1: Оператор del
print("\n1. ОПЕРАТОР del")
print(rasdelitel)

del data["a"]
print(f"После del data['a']: {data}")

# ⚠️ del вызовет KeyError, если ключа нет
try:
    del data["z"]  # Ключа нет!
except KeyError as e:
    print(f"Ошибка при del data['z']: KeyError - {e}")


# Способ 2: Метод pop() - удаляет и возвращает значение
print("\n2. МЕТОД pop() - УДАЛЯЕТ И ВОЗВРАЩАЕТ ЗНАЧЕНИЕ")
print(rasdelitel)

value = data.pop("b")
print(f"data.pop('b') вернул: {value}")
print(f"Словарь после pop('b'): {data}")

# pop() с значением по умолчанию (если ключа нет)
value = data.pop("z", "ключ не найден")
print(f"\ndata.pop('z', 'ключ не найден') = {value}")
print(f"Словарь не изменился: {data}")


# Способ 3: Метод popitem() - удаляет и возвращает последнюю пару (Python 3.7+)
print("\n3. МЕТОД popitem() - УДАЛЯЕТ ПОСЛЕДНЮЮ ПАРУ")
print(rasdelitel)

key, value = data.popitem()
print(f"data.popitem() вернул: ('{key}', {value})")
print(f"Словарь после popitem(): {data}")


# Способ 4: Метод clear() - очищает весь словарь
print("\n4. МЕТОД clear() - ОЧИСТКА ВСЕГО СЛОВАРЯ")
print(rasdelitel)

temp_dict = {"x": 1, "y": 2, "z": 3}
print(f"До clear(): {temp_dict}")
temp_dict.clear()
print(f"После clear(): {temp_dict}")


# ============================================================================
# ЧАСТЬ 5: ПРОВЕРКА НАЛИЧИЯ КЛЮЧА
# ============================================================================

print("\n" + rasdelitel)
print("ЧАСТЬ 5: ПРОВЕРКА НАЛИЧИЯ КЛЮЧА")
print(rasdelitel)

inventory = {
    "apples": 10,
    "bananas": 5,
    "oranges": 8
}

print(f"\nСловарь inventory: {inventory}")

# Способ 1: Оператор in
print("\n1. ОПЕРАТОР in")
print(rasdelitel)

has_apples = "apples" in inventory
print(f"'apples' in inventory = {has_apples}")

has_grapes = "grapes" in inventory
print(f"'grapes' in inventory = {has_grapes}")

# Оператор not in
has_no_grapes = "grapes" not in inventory
print(f"'grapes' not in inventory = {has_no_grapes}")


# Способ 2: Метод keys() - получить все ключи
print("\n2. МЕТОД keys() - ПОЛУЧИТЬ ВСЕ КЛЮЧИ")
print(rasdelitel)

all_keys = inventory.keys()
print(f"inventory.keys() = {all_keys}")
print(f"Тип: {type(all_keys)}")

# Проверка через keys()
has_apples = "apples" in inventory.keys()
print(f"'apples' in inventory.keys() = {has_apples}")

# Преобразование в список
keys_list = list(inventory.keys())
print(f"list(inventory.keys()) = {keys_list}")


# ============================================================================
# ЧАСТЬ 6: ПОЛУЧЕНИЕ КЛЮЧЕЙ, ЗНАЧЕНИЙ И ПАР
# ============================================================================

print("\n" + rasdelitel)
print("ЧАСТЬ 6: ПОЛУЧЕНИЕ КЛЮЧЕЙ, ЗНАЧЕНИЙ И ПАР")
print(rasdelitel)

student = {
    "name": "Анна",
    "age": 22,
    "course": 3,
    "gpa": 4.5
}

print(f"\nСловарь student: {student}")

# Метод keys() - получить все ключи
print("\n1. МЕТОД keys() - ВСЕ КЛЮЧИ")
print(rasdelitel)

keys = student.keys()
print(f"student.keys() = {keys}")

# Итерация по ключам
print("\nПеребор ключей:")
for key in student.keys():
    print(f"  Ключ: {key}")


# Метод values() - получить все значения
print("\n2. МЕТОД values() - ВСЕ ЗНАЧЕНИЯ")
print(rasdelitel)

values = student.values()
print(f"student.values() = {values}")

# Итерация по значениям
print("\nПеребор значений:")
for value in student.values():
    print(f"  Значение: {value}")


# Метод items() - получить все пары (ключ, значение)
print("\n3. МЕТОД items() - ВСЕ ПАРЫ (КЛЮЧ, ЗНАЧЕНИЕ)")
print(rasdelitel)

items = student.items()
print(f"student.items() = {items}")

# Итерация по парам
print("\nПеребор пар (ключ, значение):")
for key, value in student.items():
    print(f"  {key}: {value}")

# Распаковка в цикле
print("\nРаспаковка в цикле:")
for k, v in student.items():
    print(f"  {k} = {v}")


# ============================================================================
# ЧАСТЬ 7: КОПИРОВАНИЕ СЛОВАРЕЙ
# ============================================================================

print("\n" + rasdelitel)
print("ЧАСТЬ 7: КОПИРОВАНИЕ СЛОВАРЕЙ")
print(rasdelitel)

original = {
    "a": 1,
    "b": 2,
    "c": [1, 2, 3]  # Вложенный список
}

print(f"\nИсходный словарь: {original}")

# Способ 1: Метод copy() - поверхностное копирование
print("\n1. МЕТОД copy() - ПОВЕРХНОСТНОЕ КОПИРОВАНИЕ")
print(rasdelitel)

shallow_copy = original.copy()
print(f"shallow_copy = original.copy(): {shallow_copy}")

# Изменение в копии не влияет на оригинал (для простых значений)
shallow_copy["a"] = 999
print(f"\nПосле shallow_copy['a'] = 999:")
print(f"  original = {original}")
print(f"  shallow_copy = {shallow_copy}")

# ⚠️ ВНИМАНИЕ: Для вложенных объектов изменения отражаются в обоих!
shallow_copy["c"].append(4)
print(f"\nПосле shallow_copy['c'].append(4):")
print(f"  original = {original}  # Изменился!")
print(f"  shallow_copy = {shallow_copy}")


# Способ 2: Конструктор dict() - тоже поверхностное копирование
print("\n2. КОНСТРУКТОР dict() - ПОВЕРХНОСТНОЕ КОПИРОВАНИЕ")
print(rasdelitel)

dict_copy = dict(original)
print(f"dict_copy = dict(original): {dict_copy}")


# Способ 3: copy.deepcopy() - глубокое копирование
print("\n3. copy.deepcopy() - ГЛУБОКОЕ КОПИРОВАНИЕ")
print(rasdelitel)

import copy

deep_copy = copy.deepcopy(original)
print(f"deep_copy = copy.deepcopy(original): {deep_copy}")

# Теперь изменения во вложенных объектах не влияют на оригинал
deep_copy["c"].append(5)
print(f"\nПосле deep_copy['c'].append(5):")
print(f"  original = {original}  # Не изменился!")
print(f"  deep_copy = {deep_copy}")


# ============================================================================
# ЧАСТЬ 8: ОБЪЕДИНЕНИЕ СЛОВАРЕЙ
# ============================================================================

print("\n" + rasdelitel)
print("ЧАСТЬ 8: ОБЪЕДИНЕНИЕ СЛОВАРЕЙ")
print(rasdelitel)

dict1 = {"a": 1, "b": 2}
dict2 = {"c": 3, "d": 4}
dict3 = {"b": 99, "e": 5}  # Ключ "b" есть в обоих

print(f"dict1 = {dict1}")
print(f"dict2 = {dict2}")
print(f"dict3 = {dict3}")

# Способ 1: Метод update() - изменяет исходный словарь
print("\n1. МЕТОД update() - ИЗМЕНЯЕТ ИСХОДНЫЙ СЛОВАРЬ")
print(rasdelitel)

dict1_copy = dict1.copy()
dict1_copy.update(dict2)
print(f"После dict1.update(dict2): {dict1_copy}")

# При объединении значения из второго словаря перезаписывают значения первого
dict1_copy.update(dict3)
print(f"После update(dict3): {dict1_copy}  # 'b' перезаписан на 99")


# Способ 2: Оператор ** (Python 3.5+) - создает новый словарь
print("\n2. ОПЕРАТОР ** - СОЗДАЕТ НОВЫЙ СЛОВАРЬ")
print(rasdelitel)

merged = {**dict1, **dict2}
print(f"{dict1} | {dict2} = {merged}")

# При конфликте ключей побеждает последний
merged = {**dict1, **dict3}
print(f"\n{dict1} | {dict3} = {merged}  # 'b' = 99 из dict3")


# Способ 3: Оператор | (Python 3.9+) - объединение словарей
print("\n3. ОПЕРАТОР | (Python 3.9+) - ОБЪЕДИНЕНИЕ")
print(rasdelitel)

merged = dict1 | dict2
print(f"{dict1} | {dict2} = {merged}")

# Оператор |= для обновления на месте
dict1_temp = dict1.copy()
dict1_temp |= dict2
print(f"\nПосле dict1 |= dict2: {dict1_temp}")


# ============================================================================
# ЧАСТЬ 9: ВЛОЖЕННЫЕ СЛОВАРИ
# ============================================================================

print("\n" + rasdelitel)
print("ЧАСТЬ 9: ВЛОЖЕННЫЕ СЛОВАРИ")
print(rasdelitel)

# Словарь со словарями
print("\n1. СЛОВАРЬ СО СЛОВАРЯМИ")
print(rasdelitel)

students = {
    "student1": {
        "name": "Иван",
        "age": 20,
        "grades": [5, 4, 5]
    },
    "student2": {
        "name": "Мария",
        "age": 21,
        "grades": [5, 5, 4]
    }
}

print(f"Вложенный словарь: {students}")

# Доступ к вложенным значениям
print(f"\nstudents['student1']['name'] = {students['student1']['name']}")
print(f"students['student2']['grades'] = {students['student2']['grades']}")

# Изменение вложенных значений
students["student1"]["age"] = 21
print(f"\nПосле students['student1']['age'] = 21:")
print(f"  {students['student1']}")


# Словарь со списками
print("\n2. СЛОВАРЬ СО СПИСКАМИ")
print(rasdelitel)

classroom = {
    "subject": "Математика",
    "students": ["Иван", "Мария", "Петр"],
    "grades": [5, 4, 5]
}

print(f"Словарь со списками: {classroom}")
print(f"classroom['students'][0] = {classroom['students'][0]}")


# ============================================================================
# ЧАСТЬ 10: ИТЕРАЦИЯ ПО СЛОВАРЮ
# ============================================================================

print("\n" + rasdelitel)
print("ЧАСТЬ 10: ИТЕРАЦИЯ ПО СЛОВАРЮ")
print(rasdelitel)

colors = {
    "red": "#FF0000",
    "green": "#00FF00",
    "blue": "#0000FF"
}

print(f"\nСловарь colors: {colors}")

# Итерация по ключам (по умолчанию)
print("\n1. ИТЕРАЦИЯ ПО КЛЮЧАМ (ПО УМОЛЧАНИЮ)")
print(rasdelitel)

for key in colors:
    print(f"  Ключ: {key}")

# То же самое явно
for key in colors.keys():
    print(f"  Ключ: {key}")


# Итерация по значениям
print("\n2. ИТЕРАЦИЯ ПО ЗНАЧЕНИЯМ")
print(rasdelitel)

for value in colors.values():
    print(f"  Значение: {value}")


# Итерация по парам (ключ, значение)
print("\n3. ИТЕРАЦИЯ ПО ПАРАМ (КЛЮЧ, ЗНАЧЕНИЕ)")
print(rasdelitel)

for key, value in colors.items():
    print(f"  {key}: {value}")


# Итерация с enumerate() - добавить индекс
print("\n4. ИТЕРАЦИЯ С enumerate() - С ИНДЕКСОМ")
print(rasdelitel)

for index, (key, value) in enumerate(colors.items()):
    print(f"  [{index}] {key}: {value}")


# ============================================================================
# ЧАСТЬ 11: СОРТИРОВКА СЛОВАРЕЙ
# ============================================================================

print("\n" + rasdelitel)
print("ЧАСТЬ 11: СОРТИРОВКА СЛОВАРЕЙ")
print(rasdelitel)

unsorted_dict = {
    "banana": 3,
    "apple": 2,
    "cherry": 5,
    "date": 1
}

print(f"\nНесортированный словарь: {unsorted_dict}")

# Сортировка по ключам
print("\n1. СОРТИРОВКА ПО КЛЮЧАМ")
print(rasdelitel)

sorted_by_keys = dict(sorted(unsorted_dict.items()))
print(f"sorted(unsorted_dict.items()) = {sorted_by_keys}")

# Сортировка по ключам в обратном порядке
sorted_reverse = dict(sorted(unsorted_dict.items(), reverse=True))
print(f"В обратном порядке: {sorted_reverse}")


# Сортировка по значениям
print("\n2. СОРТИРОВКА ПО ЗНАЧЕНИЯМ")
print(rasdelitel)

sorted_by_values = dict(sorted(unsorted_dict.items(), key=lambda item: item[1]))
print(f"По значениям: {sorted_by_values}")

# Сортировка по значениям в обратном порядке
sorted_by_values_reverse = dict(sorted(unsorted_dict.items(), key=lambda item: item[1], reverse=True))
print(f"По значениям (обратный порядок): {sorted_by_values_reverse}")


# ============================================================================
# ЧАСТЬ 12: ПРАКТИЧЕСКИЕ ПРИМЕРЫ
# ============================================================================

print("\n" + rasdelitel)
print("ЧАСТЬ 12: ПРАКТИЧЕСКИЕ ПРИМЕРЫ")
print(rasdelitel)

# Пример 1: Подсчет частоты элементов
print("\n1. ПОДСЧЕТ ЧАСТОТЫ ЭЛЕМЕНТОВ")
print(rasdelitel)

text = "программирование"
frequency = {}

for char in text:
    frequency[char] = frequency.get(char, 0) + 1

print(f"Текст: '{text}'")
print(f"Частота символов: {frequency}")

# Более элегантный способ с setdefault()
frequency2 = {}
for char in text:
    frequency2.setdefault(char, 0)
    frequency2[char] += 1

print(f"Тот же результат: {frequency2}")


# Пример 2: Группировка данных
print("\n2. ГРУППИРОВКА ДАННЫХ")
print(rasdelitel)

students_grades = [
    ("Иван", "A"),
    ("Мария", "B"),
    ("Петр", "A"),
    ("Анна", "C"),
    ("Иван", "B")
]

# Группировка по имени студента
grouped = {}
for name, grade in students_grades:
    if name not in grouped:
        grouped[name] = []
    grouped[name].append(grade)

print(f"Группировка по имени: {grouped}")

# Более элегантный способ
grouped2 = {}
for name, grade in students_grades:
    grouped2.setdefault(name, []).append(grade)

print(f"Тот же результат: {grouped2}")


# Пример 3: Словарь как счетчик
print("\n3. СЛОВАРЬ КАК СЧЕТЧИК")
print(rasdelitel)

votes = ["яблоко", "банан", "яблоко", "апельсин", "банан", "яблоко"]

vote_count = {}
for vote in votes:
    vote_count[vote] = vote_count.get(vote, 0) + 1

print(f"Голоса: {votes}")
print(f"Подсчет голосов: {vote_count}")

# Найти победителя
winner = max(vote_count, key=vote_count.get)
print(f"Победитель: {winner} ({vote_count[winner]} голосов)")


# Пример 4: Кэширование (мемоизация)
print("\n4. КЭШИРОВАНИЕ РЕЗУЛЬТАТОВ (МЕМОИЗАЦИЯ)")
print(rasdelitel)

cache = {}

def expensive_function(n):
    """Имитация дорогой операции"""
    if n in cache:
        print(f"  Используем кэш для n={n}")
        return cache[n]
    
    print(f"  Вычисляем для n={n}")
    result = n ** 2  # Дорогая операция
    cache[n] = result
    return result

print("Первое вычисление:")
result1 = expensive_function(5)
print(f"Результат: {result1}")

print("\nВторое вычисление (тот же аргумент):")
result2 = expensive_function(5)
print(f"Результат: {result2}")

print(f"\nКэш: {cache}")


# ============================================================================
# ЧАСТЬ 13: ПОЛЕЗНЫЕ МЕТОДЫ И ФУНКЦИИ
# ============================================================================

print("\n" + rasdelitel)
print("ЧАСТЬ 13: ПОЛЕЗНЫЕ МЕТОДЫ И ФУНКЦИИ")
print(rasdelitel)

data = {"a": 1, "b": 2, "c": 3}

# len() - количество элементов
print("\n1. len() - КОЛИЧЕСТВО ЭЛЕМЕНТОВ")
print(rasdelitel)
print(f"len(data) = {len(data)}")


# Проверка на пустоту
print("\n2. ПРОВЕРКА НА ПУСТОТУ")
print(rasdelitel)

empty = {}
non_empty = {"x": 1}

print(f"Пустой словарь: {not empty}")
print(f"Непустой словарь: {not non_empty}")
print(f"Или через len(): len(empty) == 0 -> {len(empty) == 0}")


# Метод fromkeys() - создать словарь с одинаковыми значениями
print("\n3. МЕТОД fromkeys() - СОЗДАНИЕ С ОДИНАКОВЫМИ ЗНАЧЕНИЯМИ")
print(rasdelitel)

keys = ["x", "y", "z"]
default_dict = dict.fromkeys(keys, 0)
print(f"dict.fromkeys(['x', 'y', 'z'], 0) = {default_dict}")

# Без значения по умолчанию - будет None
none_dict = dict.fromkeys(keys)
print(f"dict.fromkeys(['x', 'y', 'z']) = {none_dict}")


# ============================================================================
# РЕЗЮМЕ И РЕКОМЕНДАЦИИ
# ============================================================================

print("\n" + rasdelitel)
print("РЕЗЮМЕ И РЕКОМЕНДАЦИИ")
print(rasdelitel)

print("""
✓ ОСНОВНЫЕ ОПЕРАЦИИ:

  Создание:
  • {} - пустой словарь
  • {"key": "value"} - литерал
  • dict() - конструктор
  • {x: x**2 for x in range(5)} - dict comprehension

  Доступ:
  • dict["key"] - доступ по ключу (KeyError если нет)
  • dict.get("key", default) - безопасный доступ
  • dict.setdefault("key", default) - получить или установить

  Изменение:
  • dict["key"] = value - добавить/изменить
  • dict.update(other) - обновить несколькими значениями
  • dict.pop("key") - удалить и вернуть значение
  • dict.clear() - очистить

  Итерация:
  • for key in dict - по ключам
  • for value in dict.values() - по значениям
  • for key, value in dict.items() - по парам

✓ КОГДА ИСПОЛЬЗОВАТЬ:

  • Хранение данных с именованными ключами
  • Быстрый поиск по ключу O(1)
  • Группировка и подсчет элементов
  • Кэширование результатов функций
  • Конфигурационные данные
  • JSON-подобные структуры данных

✓ ВАЖНО ЗАПОМНИТЬ:

  • Ключи должны быть неизменяемыми (str, int, tuple)
  • Ключи уникальны (дубликаты перезаписываются)
  • С Python 3.7+ словари сохраняют порядок вставки
  • copy() - поверхностное копирование
  • copy.deepcopy() - глубокое копирование
  • Используйте get() вместо [] для безопасного доступа
  • dict comprehension - мощный инструмент для создания словарей
""")

print("\n" + rasdelitel)
print("КОНЕЦ РУКОВОДСТВА ПО СЛОВАРЯМ")
print(rasdelitel)
