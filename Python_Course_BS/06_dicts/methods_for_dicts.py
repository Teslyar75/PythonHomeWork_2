# Методы словарей (dict) в Python
# Примеры с комментариями
# Словарь — изменяемая структура: ключ -> значение. Ключи уникальны и неизменяемы (hashable).

# В приведённом коде синтаксических ошибок Python нет.
my_dict = {
    "name": "Anna", 
    "age": 25, 
    "city": "Moscow",
    "address": {
        "street": "Lenina",
        "building": 10
    }
}
print(dir(my_dict))

# ============================================================
# ДОСТУП К ЭЛЕМЕНТАМ
# ============================================================

# d[key] — доступ по ключу (KeyError, если ключа нет)
print(my_dict["name"])   # "Anna"
print(my_dict["age"])    # 25
# print(my_dict["country"])  # KeyError — ключа нет

# d.get(key, default) — безопасный доступ, возвращает default если ключа нет
# Рекомендуется когда ключ может отсутствовать — избегаем KeyError
print(my_dict.get("name"))       # "Anna"
print(my_dict.get("country"))    # None — ключа нет
print(my_dict.get("country", "N/A"))  # "N/A" — значение по умолчанию

# in — проверка наличия ключа
print("name" in my_dict)    # True
print("country" in my_dict)  # False

# Доступ к вложенным словарям через get()
# Цепочка .get() с дефолтом {} — если ключа нет, получим пустой dict, 
# и следующий .get() не упадёт
person = {
    "name": "Anna",
    "address": {"city": "Moscow", "street": "Lenina", "building": 10}
}
street = person.get("address", {}).get("street")
print(street)  # "Lenina"
# Если "address" нет — безопасно:
person2 = {"name": "Ivan"}
street = person2.get("address", {}).get("street")  # None
street = person2.get("address", {}).get("street", "N/A")  # "N/A"

# Глубокая вложенность — цепочка get()
data = {"user": {"profile": {"email": "anna@mail.ru", "phone": "8-999-000-00-00"}}}
email = data.get("user", {}).get("profile", {}).get("email")
print(email)  # "anna@mail.ru"
phone = data.get("user", {}).get("profile", {}).get("phone", "нет")
print(phone)  # "8-999-000-00-00"

# Список словарей — get() для списка, затем индекс
users = {"people": [{"name": "Anna", "age": 25}, {"name": "Ivan", "age": 30}]}
people = users.get("people", [])
first = people[0] if people else {}
name = first.get("name", "Unknown")
print(name)  # "Anna"

# ============================================================
# МЕТОДЫ ПРЕДСТАВЛЕНИЯ: keys(), values(), items()
# ============================================================

# keys() — все ключи (view object, можно преобразовать в list)
print(list(my_dict.keys()))   # ['name', 'age', 'city']

# values() — все значения
print(list(my_dict.values()))  # ['Anna', 25, 'Moscow']

# items() — пары (ключ, значение) — удобно для итерации
print(list(my_dict.items()))   # [('name', 'Anna'), ('age', 25), ('city', 'Moscow')]
for key, value in my_dict.items():
    print(f"{key}: {value}")

# ============================================================
# ДОБАВЛЕНИЕ И ИЗМЕНЕНИЕ
# ============================================================

# d[key] = value — добавить или изменить элемент
my_dict["email"] = "anna@mail.ru"
print(my_dict)  # добавлен ключ "email"
my_dict["age"] = 26
print(my_dict["age"])  # 26 — значение обновлено

# setdefault(key, default) — вернуть значение, если ключ есть; иначе добавить default и вернуть его
result = my_dict.setdefault("phone", "8-999-000-00-00")
print(result)   # "8-999-000-00-00" — ключ добавлен
result = my_dict.setdefault("name", "Unknown")
print(result)   # "Anna" — ключ уже был, вернулось существующее значение

# update(other) — добавить/обновить несколько пар из другого dict или итерируемого
my_dict.update({"country": "Russia", "age": 27})
print(my_dict)
# или: my_dict.update([("a", 1), ("b", 2)])

# ============================================================
# УДАЛЕНИЕ
# ============================================================

# pop(key, default) — удалить ключ и вернуть значение (default если ключа нет)
value = my_dict.pop("phone")
print(value, "phone" in my_dict)  # "8-999-000-00-00", False
# value = my_dict.pop("missing", "default")  # вернёт "default", KeyError не будет

# popitem() — удалить и вернуть последнюю пару (ключ, значение)
pair = my_dict.popitem()
print(pair)  # ('country', 'Russia') — LIFO в Python 3.7+

# del d[key] — удалить ключ (KeyError если нет)
# del my_dict["key"]

# clear() — удалить все элементы
copy_dict = my_dict.copy()
copy_dict.clear()
print(copy_dict)  # {}

# ============================================================
# КОПИРОВАНИЕ
# ============================================================

# copy() — поверхностная копия (новый словарь, независимый от оригинала)
# Без .copy(): присваивание ref = d создаёт ссылку на тот же объект — изменения затронут оба.
original = {"a": 1, "b": 2}
shallow = original.copy()
shallow["a"] = 999
print(original)  # {"a": 1, "b": 2} — оригинал не изменился
print(shallow)   # {"a": 999, "b": 2}

# ============================================================
# fromkeys() — создать словарь из последовательности ключей
# ============================================================

keys = ["a", "b", "c"]
d = dict.fromkeys(keys)
print(d)  # {'a': None, 'b': None, 'c': None}
d = dict.fromkeys(keys, 0)
print(d)  # {'a': 0, 'b': 0, 'c': 0}

# ============================================================
# ПРЕОБРАЗОВАНИЕ (Conversion)
# ============================================================

# Словарь -> список ключей, значений, пар
d = {"x": 1, "y": 2, "z": 3}
print(list(d.keys()))    # ['x', 'y', 'z']
print(list(d.values()))  # [1, 2, 3]
print(list(d.items()))   # [('x', 1), ('y', 2), ('z', 3)]

# Список пар -> словарь
pairs = [("a", 1), ("b", 2), ("c", 3)]
d = dict(pairs)
print(d)  # {'a': 1, 'b': 2, 'c': 3}

# Два списка -> словарь (zip)
keys = ["name", "age"]
values = ["Ivan", 30]
d = dict(zip(keys, values))
print(d)  # {'name': 'Ivan', 'age': 30}

# ============================================================
# ОБЪЕДИНЕНИЕ СЛОВАРЕЙ (Merging)
# ============================================================

# Оператор | (Python 3.9+) — объединение, правый перезаписывает левый
d1 = {"a": 1, "b": 2}
d2 = {"b": 20, "c": 3}
merged = d1 | d2
print(merged)  # {'a': 1, 'b': 20, 'c': 3}

# update() — объединение на месте (изменяет словарь)
d1 = {"a": 1, "b": 2}
d1.update({"b": 20, "c": 3})
print(d1)  # {'a': 1, 'b': 20, 'c': 3}

# Распаковка ** — объединение без изменения исходных
d1 = {"a": 1, "b": 2}
d2 = {"b": 20, "c": 3}
merged = {**d1, **d2}
print(merged)  # {'a': 1, 'b': 20, 'c': 3}

# ============================================================
# СЛОВАРНЫЕ ВЫРАЖЕНИЯ (Dict comprehension)
# ============================================================

# Создание словаря из итерируемого
squares = {x: x**2 for x in range(5)}
print(squares)  # {0: 0, 1: 1, 2: 4, 3: 9, 4: 16}

# С условием
evens = {x: x*2 for x in range(10) if x % 2 == 0}
print(evens)  # {0: 0, 2: 4, 4: 8, 6: 12, 8: 16}

# Инверсия ключей и значений
d = {"a": 1, "b": 2, "c": 3}
inverted = {v: k for k, v in d.items()}
print(inverted)  # {1: 'a', 2: 'b', 3: 'c'}

# ============================================================
# len(), sorted()
# ============================================================

# len(d) — количество пар ключ-значение
print(len(my_dict))

# sorted(d) — отсортированный список ключей
d = {"c": 3, "a": 1, "b": 2}
print(sorted(d))  # ['a', 'b', 'c']
print(sorted(d.keys()))   # то же
print(sorted(d.items()))  # [('a', 1), ('b', 2), ('c', 3)]
