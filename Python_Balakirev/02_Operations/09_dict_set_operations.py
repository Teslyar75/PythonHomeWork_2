# Операции со словарями (dict) и множествами (set)

rasdelitel = "─" * 70
print(rasdelitel)
print("ОПЕРАЦИИ СО СЛОВАРЯМИ (DICT)")
print(rasdelitel)

# Словарь - коллекция пар "ключ: значение"
# Создание словарей
person = {
    "name": "Иван",
    "age": 25,
    "city": "Москва"
}

print("Словарь person:")
print(person)

# Пустой словарь
empty_dict = {}
print(f"\nПустой словарь: {empty_dict}")

# Создание через dict()
user = dict(username="john", email="john@example.com", active=True)
print(f"Словарь через dict(): {user}")

print("\n" + rasdelitel)
print("ДОСТУП К ЭЛЕМЕНТАМ")
print(rasdelitel)

person = {
    "name": "Мария",
    "age": 30,
    "city": "Санкт-Петербург",
    "profession": "программист"
}

print(f"Словарь: {person}")
print()

# Доступ по ключу через []
name = person["name"]
print(f"person['name']: {name}")

age = person["age"]
print(f"person['age']: {age}")

# get() - безопасный доступ (не вызывает ошибку, если ключа нет)
city = person.get("city")
print(f"\nperson.get('city'): {city}")

salary = person.get("salary")  # Ключа нет, вернёт None
print(f"person.get('salary'): {salary}")

# get() с значением по умолчанию
salary = person.get("salary", 0)  # Если ключа нет, вернёт 0
print(f"person.get('salary', 0): {salary}")

# ❌ Ошибка при доступе к несуществующему ключу
try:
    phone = person["phone"]
except KeyError as e:
    print(f"\nОшибка доступа к person['phone']: {e}")

print("\n" + rasdelitel)
print("ДОБАВЛЕНИЕ И ИЗМЕНЕНИЕ")
print(rasdelitel)

person = {"name": "Пётр", "age": 28}
print(f"Исходный словарь: {person}")
print()

# Добавление нового ключа
person["city"] = "Казань"
print(f"После добавления city: {person}")

# Изменение существующего значения
person["age"] = 29
print(f"После изменения age: {person}")

# Добавление нескольких пар через update()
person.update({"profession": "дизайнер", "salary": 80000})
print(f"После update(): {person}")

# update() может принимать именованные аргументы
person.update(email="petr@example.com", phone="+7-123-456")
print(f"После update() с аргументами: {person}")

# setdefault() - установить значение, если ключа нет
result = person.setdefault("country", "Россия")
print(f"\nsetdefault('country', 'Россия'): {result}")
print(f"Словарь: {person}")

# Если ключ есть, setdefault не изменит его
result = person.setdefault("name", "Иван")
print(f"setdefault('name', 'Иван'): {result} (не изменилось)")

print("\n" + rasdelitel)
print("УДАЛЕНИЕ ЭЛЕМЕНТОВ")
print(rasdelitel)

person = {
    "name": "Анна",
    "age": 27,
    "city": "Новосибирск",
    "profession": "учитель",
    "salary": 50000
}

print(f"Исходный словарь: {person}")
print()

# del - удалить ключ
del person["salary"]
print(f"После del person['salary']: {person}")

# pop(key) - удалить и вернуть значение
city = person.pop("city")
print(f"После pop('city'): {person}")
print(f"Удалённое значение: {city}")

# pop() с значением по умолчанию
phone = person.pop("phone", "не указан")
print(f"pop('phone', 'не указан'): {phone}")

# popitem() - удалить и вернуть последнюю пару (Python 3.7+)
last_item = person.popitem()
print(f"popitem() вернул: {last_item}")
print(f"Словарь после popitem(): {person}")

# clear() - очистить весь словарь
temp = {"a": 1, "b": 2}
print(f"\nПеред clear(): {temp}")
temp.clear()
print(f"После clear(): {temp}")

print("\n" + rasdelitel)
print("ПРОВЕРКА НАЛИЧИЯ КЛЮЧЕЙ")
print(rasdelitel)

person = {"name": "Олег", "age": 32, "city": "Екатеринбург"}
print(f"Словарь: {person}")
print()

# in - проверка наличия ключа
print(f"'name' в словаре: {'name' in person}")
print(f"'salary' в словаре: {'salary' in person}")

# not in
print(f"'email' не в словаре: {'email' not in person}")

print("\n" + rasdelitel)
print("ПОЛУЧЕНИЕ КЛЮЧЕЙ, ЗНАЧЕНИЙ, ПАР")
print(rasdelitel)

person = {"name": "Елена", "age": 24, "city": "Самара"}
print(f"Словарь: {person}")
print()

# keys() - получить все ключи
keys = person.keys()
print(f"keys(): {keys}")
print(f"Список ключей: {list(keys)}")

# values() - получить все значения
values = person.values()
print(f"\nvalues(): {values}")
print(f"Список значений: {list(values)}")

# items() - получить все пары (ключ, значение)
items = person.items()
print(f"\nitems(): {items}")
print(f"Список пар: {list(items)}")

print("\n" + rasdelitel)
print("ИТЕРАЦИЯ ПО СЛОВАРЮ")
print(rasdelitel)

person = {"name": "Дмитрий", "age": 35, "city": "Уфа"}
print(f"Словарь: {person}\n")

# Итерация по ключам (по умолчанию)
print("Итерация по ключам:")
for key in person:
    print(f"  {key}: {person[key]}")

# Итерация по значениям
print("\nИтерация по значениям:")
for value in person.values():
    print(f"  {value}")

# Итерация по парам (ключ, значение)
print("\nИтерация по парам:")
for key, value in person.items():
    print(f"  {key} = {value}")

print("\n" + rasdelitel)
print("КОПИРОВАНИЕ СЛОВАРЯ")
print(rasdelitel)

original = {"a": 1, "b": 2, "c": 3}
print(f"Оригинал: {original}")

# ❌ Неправильное копирование - копируется ссылка!
wrong_copy = original
wrong_copy["d"] = 4
print(f"После изменения wrong_copy: {original}")  # Изменился оригинал!

# ✅ Правильное копирование - метод copy()
original = {"a": 1, "b": 2, "c": 3}
correct_copy = original.copy()
correct_copy["d"] = 4
print(f"\nОригинал: {original}")
print(f"Копия: {correct_copy}")

# Глубокое копирование (для вложенных словарей)
import copy
nested = {"user": {"name": "Иван", "age": 25}}
deep_copy = copy.deepcopy(nested)
deep_copy["user"]["age"] = 30
print(f"\nОригинал вложенный: {nested}")
print(f"Глубокая копия: {deep_copy}")

print("\n" + rasdelitel)
print("СЛОВАРНЫЕ ВКЛЮЧЕНИЯ (DICT COMPREHENSIONS)")
print(rasdelitel)

# Создание словаря из списка
numbers = [1, 2, 3, 4, 5]
squares = {x: x**2 for x in numbers}
print(f"Квадраты: {squares}")

# С условием
even_squares = {x: x**2 for x in range(10) if x % 2 == 0}
print(f"Квадраты чётных: {even_squares}")

# Инвертирование словаря (ключи ↔ значения)
original = {"a": 1, "b": 2, "c": 3}
inverted = {value: key for key, value in original.items()}
print(f"\nОригинал: {original}")
print(f"Инвертированный: {inverted}")

print("\n" + rasdelitel)
print("ОБЪЕДИНЕНИЕ СЛОВАРЕЙ")
print(rasdelitel)

dict1 = {"a": 1, "b": 2}
dict2 = {"c": 3, "d": 4}
dict3 = {"b": 20, "e": 5}  # b дублируется

print(f"dict1: {dict1}")
print(f"dict2: {dict2}")
print(f"dict3: {dict3}")
print()

# update() изменяет словарь
dict1_copy = dict1.copy()
dict1_copy.update(dict2)
print(f"dict1.update(dict2): {dict1_copy}")

# Python 3.9+: оператор |
merged = dict1 | dict2 | dict3
print(f"dict1 | dict2 | dict3: {merged}")

# Распаковка через **
merged = {**dict1, **dict2, **dict3}
print(f"{{**dict1, **dict2, **dict3}}: {merged}")

print("\n" + rasdelitel)
print("ОПЕРАЦИИ С МНОЖЕСТВАМИ (SET)")
print(rasdelitel)

# Множество - неупорядоченная коллекция уникальных элементов
# Создание множеств
numbers_set = {1, 2, 3, 4, 5}
print(f"Множество чисел: {numbers_set}")

# Автоматическое удаление дубликатов!
duplicates = {1, 2, 2, 3, 3, 3, 4, 5}
print(f"Множество с дубликатами: {duplicates}")  # Дубликаты удалены

# Создание через set()
from_list = set([1, 2, 3, 2, 1])
print(f"Из списка: {from_list}")

from_string = set("hello")
print(f"Из строки 'hello': {from_string}")

# Пустое множество (НЕ {}, это пустой словарь!)
empty_set = set()
print(f"Пустое множество: {empty_set}, тип: {type(empty_set)}")

print("\n" + rasdelitel)
print("ДОБАВЛЕНИЕ И УДАЛЕНИЕ")
print(rasdelitel)

fruits = {"яблоко", "банан", "апельсин"}
print(f"Исходное множество: {fruits}")
print()

# add() - добавить элемент
fruits.add("груша")
print(f"После add('груша'): {fruits}")

# Добавление существующего элемента - ничего не произойдёт
fruits.add("яблоко")
print(f"После add('яблоко'): {fruits} (дубликат не добавлен)")

# update() - добавить несколько элементов
fruits.update(["киви", "манго"])
print(f"После update(['киви', 'манго']): {fruits}")

# remove() - удалить элемент (ошибка, если элемента нет)
fruits.remove("банан")
print(f"\nПосле remove('банан'): {fruits}")

# discard() - удалить элемент (без ошибки, если нет)
fruits.discard("вишня")  # Элемента нет, но ошибки не будет
print(f"После discard('вишня'): {fruits}")

# pop() - удалить и вернуть случайный элемент
removed = fruits.pop()
print(f"pop() вернул: {removed}")
print(f"Множество после pop(): {fruits}")

# clear() - очистить множество
temp_set = {1, 2, 3}
temp_set.clear()
print(f"\nПосле clear(): {temp_set}")

print("\n" + rasdelitel)
print("ОПЕРАЦИИ НАД МНОЖЕСТВАМИ")
print(rasdelitel)

set_a = {1, 2, 3, 4, 5}
set_b = {4, 5, 6, 7, 8}
set_c = {1, 2, 3}

print(f"Множество A: {set_a}")
print(f"Множество B: {set_b}")
print(f"Множество C: {set_c}")
print()

# ОБЪЕДИНЕНИЕ (union) - все элементы из обоих множеств
union = set_a | set_b
print(f"A | B (объединение): {union}")
union_method = set_a.union(set_b)
print(f"A.union(B): {union_method}")

# ПЕРЕСЕЧЕНИЕ (intersection) - общие элементы
intersection = set_a & set_b
print(f"\nA & B (пересечение): {intersection}")
intersection_method = set_a.intersection(set_b)
print(f"A.intersection(B): {intersection_method}")

# РАЗНОСТЬ (difference) - элементы A, которых нет в B
difference = set_a - set_b
print(f"\nA - B (разность): {difference}")
difference_method = set_a.difference(set_b)
print(f"A.difference(B): {difference_method}")

# СИММЕТРИЧЕСКАЯ РАЗНОСТЬ (symmetric difference) - элементы, которые есть только в одном
sym_diff = set_a ^ set_b
print(f"\nA ^ B (симметрическая разность): {sym_diff}")
sym_diff_method = set_a.symmetric_difference(set_b)
print(f"A.symmetric_difference(B): {sym_diff_method}")

print("\n" + rasdelitel)
print("ПРОВЕРКА ПОДМНОЖЕСТВ И НАДМНОЖЕСТВ")
print(rasdelitel)

set_a = {1, 2, 3, 4, 5}
set_c = {1, 2, 3}
set_d = {1, 2, 3, 4, 5}

print(f"A: {set_a}")
print(f"C: {set_c}")
print(f"D: {set_d}")
print()

# issubset() - является ли подмножеством
print(f"C подмножество A: {set_c.issubset(set_a)}")      # True
print(f"C <= A: {set_c <= set_a}")                        # True
print(f"A подмножество C: {set_a.issubset(set_c)}")      # False

# issuperset() - является ли надмножеством
print(f"\nA надмножество C: {set_a.issuperset(set_c)}")  # True
print(f"A >= C: {set_a >= set_c}")                        # True

# Строгое подмножество (<) и надмножество (>)
print(f"\nC < A (строгое подмножество): {set_c < set_a}")  # True
print(f"D < A (строгое подмножество): {set_d < set_a}")    # False (равны)

# isdisjoint() - нет общих элементов
set_x = {1, 2, 3}
set_y = {4, 5, 6}
set_z = {3, 4, 5}
print(f"\nX: {set_x}, Y: {set_y}")
print(f"X и Y не пересекаются: {set_x.isdisjoint(set_y)}")  # True
print(f"X и Z не пересекаются: {set_x.isdisjoint(set_z)}")  # False

print("\n" + rasdelitel)
print("ПРОВЕРКА ПРИНАДЛЕЖНОСТИ")
print(rasdelitel)

fruits = {"яблоко", "банан", "апельсин"}
print(f"Множество: {fruits}")
print()

print(f"'яблоко' в множестве: {'яблоко' in fruits}")
print(f"'груша' в множестве: {'груша' in fruits}")
print(f"'вишня' не в множестве: {'вишня' not in fruits}")

# Размер множества
print(f"\nРазмер множества: {len(fruits)}")

print("\n" + rasdelitel)
print("ПРИМЕНЕНИЕ МНОЖЕСТВ")
print(rasdelitel)

# 1. Удаление дубликатов из списка
numbers_with_duplicates = [1, 2, 2, 3, 3, 3, 4, 5, 5]
unique_numbers = list(set(numbers_with_duplicates))
print(f"Список с дубликатами: {numbers_with_duplicates}")
print(f"Уникальные элементы: {unique_numbers}")

# 2. Быстрая проверка принадлежности (O(1) vs O(n) для списка)
# Для больших коллекций множество намного быстрее
large_list = list(range(10000))
large_set = set(range(10000))

# Проверка in для set работает мгновенно, для list - медленно

# 3. Операции над коллекциями
print("\n3. Кто посетил магазин и/или сайт:")
shop_visitors = {"Иван", "Петр", "Ольга", "Мария"}
site_visitors = {"Иван", "Дмитрий", "Петр", "Анна"}

both = shop_visitors & site_visitors
print(f"Посетили и магазин, и сайт: {both}")

only_shop = shop_visitors - site_visitors
print(f"Только магазин: {only_shop}")

only_site = site_visitors - shop_visitors
print(f"Только сайт: {only_site}")

all_visitors = shop_visitors | site_visitors
print(f"Все посетители: {all_visitors}")

print("\n" + rasdelitel)
print("ЗАМОРОЖЕННОЕ МНОЖЕСТВО (FROZENSET)")
print(rasdelitel)

# frozenset - неизменяемое множество
# Может быть ключом словаря или элементом множества
frozen = frozenset([1, 2, 3, 4, 5])
print(f"Замороженное множество: {frozen}")

# ❌ Нельзя изменить
try:
    frozen.add(6)
except AttributeError as e:
    print(f"Ошибка при попытке изменить: {e}")

# ✅ Можно использовать как ключ словаря
dict_with_frozen = {frozen: "значение"}
print(f"\nСловарь с frozenset как ключом: {dict_with_frozen}")

# Все операции множеств работают
other_frozen = frozenset([4, 5, 6, 7])
union = frozen | other_frozen
print(f"Объединение frozenset: {union}")

print("\n" + rasdelitel)
print("ИТОГИ")
print(rasdelitel)
print("""
СЛОВАРЬ (DICT) - коллекция пар ключ:значение:
  Создание: {"key": "value"} или dict()
  Доступ: dict[key], dict.get(key)
  Методы: keys(), values(), items(), update(), pop(), clear()
  Операции: in, len()
  Особенности: быстрый поиск O(1), порядок сохраняется (Python 3.7+)

МНОЖЕСТВО (SET) - неупорядоченная коллекция уникальных элементов:
  Создание: {1, 2, 3} или set()
  Методы: add(), remove(), discard(), update(), clear()
  Операции:
    | (union) - объединение
    & (intersection) - пересечение
    - (difference) - разность
    ^ (symmetric_difference) - симметрическая разность
  Проверки: issubset(), issuperset(), isdisjoint()
  Особенности: быстрая проверка принадлежности O(1), автоудаление дубликатов

FROZENSET - неизменяемое множество:
  Создание: frozenset([1, 2, 3])
  Можно использовать как ключ словаря
  Все операции множеств, кроме изменяющих
""")
