# Руководство по стилю кода Python

## Содержание
1. [Служебные слова (Keywords)](#служебные-слова-keywords)
2. [Правила именования переменных](#правила-именования-переменных)
3. [Правила именования констант](#правила-именования-констант)
4. [Общие правила стиля кода (PEP 8)](#общие-правила-стиля-кода-pep-8)
5. [Документирование кода](#документирование-кода)
6. [Лучшие практики](#лучшие-практики)

---

## Служебные слова (Keywords)

### ⛔ Зарезервированные слова Python 3.x

Эти слова **НЕЛЬЗЯ** использовать для названий переменных, функций, классов:

```python
False      await      else       import     pass
None       break      except     in         raise
True       class      finally    is         return
and        continue   for        lambda     try
as         def        from       nonlocal   while
assert     del        global     not        with
async      elif       if         or         yield
```

**Всего: 35 служебных слов**                        

### 📋 Полный список с описанием

| Служебное слово  | Назначение                    | Пример                  |
|----------------- |------------                   |--------                 |
| `False`          | Логическое значение "ложь"    | `is_active = False`     |
| `None`           | Отсутствие значения           | `result = None`         |
| `True`           | Логическое значение "истина"  | `is_valid = True`       |
| `and`            | Логическое И                  | `if x > 0 and x < 10:`  |
| `as`             | Переименование при импорте    | `import numpy as np`    |
| `assert`         | Проверка утверждения          | `assert x > 0`          |
| `async`          | Асинхронная функция           | `async def fetch():`    |
| `await`          | Ожидание асинхронной операции | `result = await fetch()`|
| `break`          | Прерывание цикла              | `break`                 |
| `class`          | Определение класса            | `class User:`           |
| `continue`       | Переход к следующей итерации  | `continue`              |
| `def`            | Определение функции           | `def calculate():`      |
| `del`            | Удаление объекта              | `del variable`          |
| `elif`           | Иначе если (в условии)        | `elif x > 10:`          |
| `else`           | Иначе                         | `else:`                 |
| `except`         | Обработка исключения          | `except ValueError:`    |
| `finally`        | Блок finally в try            | `finally:`              |
| `for`            | Цикл for                      | `for i in range(10):`   |
| `from`           | Импорт из модуля              | `from math import sqrt` |
| `global`         | Глобальная переменная         | `global counter`        |
| `if`             | Условие                       | `if x > 0:`             |
| `import`         | Импорт модуля                 | `import math`           |
| `in`             | Проверка принадлежности       | `if x in list:`         |
| `is`             | Проверка идентичности         | `if x is None:`         |
| `lambda`         | Анонимная функция             | `lambda x: x * 2`       |
| `nonlocal`       | Переменная из внешней области | `nonlocal count`        |
| `not`            | Логическое НЕ                 | `if not is_valid:`      |
| `or`             | Логическое ИЛИ                | `if x < 0 or x > 10:`   |
| `pass`           | Пустая операция               | `pass`                  |
| `raise`          | Вызов исключения              | `raise ValueError()`    |
| `return`         | Возврат значения из функции   | `return result`         |
| `try`            | Блок try для обработки ошибок | `try:`                  |
| `while`          | Цикл while                    | `while x > 0:`          |
| `with`           | Менеджер контекста            | `with open('file.txt'):`|
| `yield`          | Генератор                     | `yield value`           |

### 🔍 Как проверить, является ли слово служебным?

```python
import keyword

# Проверить одно слово
print(keyword.iskeyword('if'))      # True
print(keyword.iskeyword('myvar'))   # False

# Получить список всех служебных слов
print(keyword.kwlist)

# Вывод (Python 3.10+):
# ['False', 'None', 'True', 'and', 'as', 'assert', 'async', 'await', 
#  'break', 'class', 'continue', 'def', 'del', 'elif', 'else', 'except', 
#  'finally', 'for', 'from', 'global', 'if', 'import', 'in', 'is', 
#  'lambda', 'nonlocal', 'not', 'or', 'pass', 'raise', 'return', 'try', 
#  'while', 'with', 'yield']
```

### ⚠️ Что произойдёт, если использовать служебное слово?

```python
# ❌ НЕПРАВИЛЬНО - будет ошибка!
class = "Mathematics"  # SyntaxError: invalid syntax
for = 5                # SyntaxError: invalid syntax
if = True              # SyntaxError: invalid syntax
```

---

## Правила именования переменных

### ✅ Основные правила (обязательные)

1. **Начинаться с буквы или подчёркивания**
   ```python
   # ✅ Правильно
   name = "Иван"
   _private = 42
   user1 = "test"
   
   # ❌ Неправильно
   1user = "test"      # SyntaxError
   @name = "test"      # SyntaxError
   ```

2. **Содержать только буквы, цифры и подчёркивания**
   ```python
   # ✅ Правильно
   user_name = "Иван"
   age2 = 25
   _temp_var = 100
   
   # ❌ Неправильно
   user-name = "test"  # SyntaxError (дефис запрещён)
   user.name = "test"  # Это обращение к атрибуту
   user name = "test"  # SyntaxError (пробел запрещён)
   ```

3. **Регистрозависимые**
   ```python
   name = "Иван"
   Name = "Петр"
   NAME = "Мария"
   # Это три разные переменные!
   ```

4. **Не быть служебным словом**
   ```python
   # ❌ Неправильно
   class = "A"        # SyntaxError
   
   # ✅ Правильно
   class_name = "A"
   ```

### 📝 Стандарты именования (PEP 8)

#### 1. **snake_case** для переменных и функций

```python
# ✅ Правильно (snake_case)
user_name = "Иван"
first_name = "Пётр"
total_count = 100
is_active = True

def calculate_total_price():
    pass

def get_user_info():
    pass
```

#### 2. **Избегайте однобуквенных имён** (кроме счётчиков)

```python
# ❌ Плохо
a = "Иван"
b = 25
c = "Москва"

# ✅ Хорошо
name = "Иван"
age = 25
city = "Москва"

# ✅ Допустимо для счётчиков
for i in range(10):
    print(i)

for x, y in coordinates:
    print(x, y)
```

#### 3. **Используйте понятные имена**

```python
# ❌ Плохо
d = 86400  # Что это?
tmp = user_data
x = calculate()

# ✅ Хорошо
seconds_per_day = 86400
temp_user_data = user_data
total_price = calculate()
```

#### 4. **Булевы переменные с префиксами**

```python
# ✅ Хорошо
is_active = True
has_permission = False
can_edit = True
should_update = False
was_deleted = True
```

#### 5. **Коллекции во множественном числе**

```python
# ✅ Хорошо
users = ["Иван", "Петр", "Мария"]
names = ["Alice", "Bob"]
students = [...]

# Для одного элемента - единственное число
user = "Иван"
name = "Alice"
student = {...}
```

### 🎯 Специальные соглашения

#### Подчёркивания в именах

1. **Одно подчёркивание в начале `_var`** - "внутреннее использование"
   ```python
   _internal_var = 42  # Намёк, что это для внутреннего использования
   ```

2. **Два подчёркивания в начале `__var`** - name mangling в классах
   ```python
   class MyClass:
       __private_var = 42  # "Приватная" переменная класса
   ```

3. **Два подчёркивания с обеих сторон `__var__`** - специальные методы Python
   ```python
   __init__    # Конструктор
   __str__     # Строковое представление
   __len__     # Длина объекта
   # Не создавайте свои __custom__ имена!
   ```

4. **Одно подчёркивание `_`** - игнорируемое значение
   ```python
   for _ in range(5):
       print("Hello")
   
   _, y, _ = (1, 2, 3)  # Интересует только y
   ```

---

## Правила именования констант

### 📌 UPPERCASE_WITH_UNDERSCORES

```python
# ✅ Правильно - константы
MAX_SIZE = 100
DEFAULT_TIMEOUT = 30
PI = 3.14159
DATABASE_URL = "postgresql://localhost/mydb"
API_KEY = "secret_key"
MAX_RETRY_ATTEMPTS = 3

# Использование
if size > MAX_SIZE:
    raise ValueError(f"Размер не может превышать {MAX_SIZE}")
```

### 🎯 Где размещать константы

1. **В начале файла** (после импортов)
   ```python
   import os
   import sys
   
   # Константы
   MAX_CONNECTIONS = 100
   TIMEOUT = 30
   DEBUG = True
   
   # Далее код
   def connect():
       pass
   ```

2. **В отдельном файле `constants.py`** для больших проектов
   ```python
   # constants.py
   DATABASE_HOST = "localhost"
   DATABASE_PORT = 5432
   MAX_UPLOAD_SIZE = 5 * 1024 * 1024  # 5 MB
   ALLOWED_EXTENSIONS = {'.jpg', '.png', '.gif'}
   ```

3. **В классе** (константы класса)
   ```python
   class Config:
       MAX_RETRIES = 3
       TIMEOUT = 30
       DEBUG = False
   ```

### ⚠️ Важное замечание

В Python **нет истинных констант** - технически их можно изменить:
```python
MAX_SIZE = 100
MAX_SIZE = 200  # Работает, но НЕ ДЕЛАЙТЕ ТАК!
```

UPPERCASE - это **соглашение**, показывающее другим программистам, что значение не должно меняться.

---

## Общие правила стиля кода (PEP 8)

### 📏 1. Отступы и длина строк

#### Отступы: 4 пробела (НЕ табуляция!)

```python
# ✅ Правильно
def calculate():
    result = 0
    for i in range(10):
        result += i
    return result

# ❌ Неправильно (2 пробела)
def calculate():
  result = 0
  return result
```

#### Длина строки: максимум 79 символов

```python
# ❌ Слишком длинная строка
user_info = {"name": "Иван", "age": 25, "city": "Москва", "email": "ivan@example.com", "phone": "+7-123-456-78-90"}

# ✅ Правильно - перенос на новые строки
user_info = {
    "name": "Иван",
    "age": 25,
    "city": "Москва",
    "email": "ivan@example.com",
    "phone": "+7-123-456-78-90"
}
```

### 📦 2. Пробелы

#### Вокруг операторов

```python
# ✅ Правильно
x = 5
y = x + 10
result = (a + b) * (c - d)

# ❌ Неправильно
x=5
y=x+10
result=(a+b)*(c-d)
```

#### После запятых

```python
# ✅ Правильно
my_list = [1, 2, 3, 4, 5]
result = function(arg1, arg2, arg3)

# ❌ Неправильно
my_list = [1,2,3,4,5]
result = function(arg1,arg2,arg3)
```

#### НЕ ставить пробелы

```python
# ✅ Правильно
my_list[0]
my_dict['key']
function(arg)

# ❌ Неправильно
my_list [0]
my_dict ['key']
function (arg)
```

### 📄 3. Пустые строки

```python
# ✅ Правильно

# Две пустые строки перед классом/функцией верхнего уровня
import os


def function1():
    pass


def function2():
    pass


class MyClass:
    # Одна пустая строка между методами
    def method1(self):
        pass
    
    def method2(self):
        pass
```

### 📥 4. Импорты

```python
# ✅ Правильно - импорты в начале файла

# 1. Стандартная библиотека
import os
import sys
from datetime import datetime

# 2. Сторонние библиотеки
import numpy as np
import pandas as pd

# 3. Локальные импорты
from myproject.utils import helper
from myproject.models import User


# ❌ Неправильно
import os, sys  # Не объединять импорты в одну строку
from datetime import *  # Не использовать *
```

### 🔤 5. Кавычки

```python
# Используйте одинарные или двойные кавычки консистентно
# В Python оба варианта равноправны

# ✅ Вариант 1: одинарные кавычки
name = 'Иван'
message = 'Привет, мир!'

# ✅ Вариант 2: двойные кавычки
name = "Иван"
message = "Привет, мир!"

# Используйте тройные кавычки для многострочных строк
text = """
Это многострочный
текст
"""
```

### 📋 6. Комментарии

```python
# ✅ Правильно

# Комментарий к блоку кода
# объясняет, что делает следующий фрагмент
result = complex_calculation()

x = 5  # Комментарий в конце строки (с двумя пробелами перед #)


# ❌ Неправильно
#Нет пробела после #
x=5# Нет пробелов
```

### 🎨 7. Именование разных сущностей

| Тип         | Стиль               | Пример                            |
|-----        |-------              |--------                           |
| Переменные  | snake_case          | `user_name`, `total_count`        |
| Функции     | snake_case          | `calculate_total()`, `get_user()` |
| Константы   | UPPER_CASE          | `MAX_SIZE`, `API_KEY`             |
| Классы      | PascalCase          | `UserProfile`, `DataProcessor`    |
| Модули      | snake_case          | `my_module.py`, `utils.py`        |
| Пакеты      | lowercase           | `mypackage/`                      |
| "Приватные" | _leading_underscore | `_internal_var`                   |

### 💡 8. Сравнения

```python
# ✅ Правильно
if x is None:
    pass

if x is not None:
    pass

if value:  # Проверка на истинность
    pass

if not value:  # Проверка на ложность
    pass


# ❌ Неправильно
if x == None:  # Используйте 'is', а не '=='
    pass

if value == True:  # Избыточно
    pass
```

### 🔄 9. Возврат значений

```python
# ✅ Правильно
def is_valid(x):
    return x > 0

# Используйте напрямую
if is_valid(value):
    pass


# ❌ Неправильно
def is_valid(x):
    if x > 0:
        return True
    else:
        return False

# Избыточное сравнение
if is_valid(value) == True:
    pass
```

---

## Документирование кода

### 📝 Docstrings (строки документации)

```python
def calculate_total_price(items, discount=0):
    """
    Вычисляет общую стоимость товаров с учётом скидки.
    
    Args:
        items (list): Список товаров с ценами
        discount (float): Скидка в процентах (0-100)
    
    Returns:
        float: Общая стоимость после применения скидки
    
    Raises:
        ValueError: Если скидка вне диапазона 0-100
    
    Example:
        >>> calculate_total_price([100, 200, 300], 10)
        540.0
    """
    if not 0 <= discount <= 100:
        raise ValueError("Скидка должна быть от 0 до 100")
    
    total = sum(items)
    return total * (1 - discount / 100)


class User:
    """
    Класс для представления пользователя системы.
    
    Attributes:
        name (str): Имя пользователя
        email (str): Email адрес
        age (int): Возраст пользователя
    """
    
    def __init__(self, name, email, age):
        """Инициализирует нового пользователя."""
        self.name = name
        self.email = email
        self.age = age
```

---

## Лучшие практики

### ✨ 1. Используйте f-strings (Python 3.6+)

```python
name = "Иван"
age = 25

# ✅ Современный способ (f-string)
message = f"Привет, {name}! Тебе {age} лет."

# ⚠️ Старый способ (работает, но менее читаемо)
message = "Привет, {}! Тебе {} лет.".format(name, age)
message = "Привет, %s! Тебе %d лет." % (name, age)
```

### 🎯 2. Используйте списковые включения (list comprehensions)

```python
# ✅ Хорошо (list comprehension)
squares = [x**2 for x in range(10)]  # список квадратов чисел от 0 до 9
even_numbers = [x for x in range(21) if x % 2 == 0]  # список чётных чисел от 0 до 20

# ⚠️ Работает, но менее питоничесно
squares = []
for x in range(10):
    squares.append(x**2)
```

### 🔍 3. Используйте enumerate и zip

```python
# ✅ Хорошо
names = ["Иван", "Петр", "Мария"]

# enumerate - для получения индекса и значения
for index, name in enumerate(names):
    print(f"{index}: {name}")

# zip - для итерации по нескольким спискам
ages = [25, 30, 28]
for name, age in zip(names, ages):
    print(f"{name}: {age}")


# ❌ Плохо
for i in range(len(names)):
    print(f"{i}: {names[i]}")
```

### 📦 4. Используйте контекстные менеджеры

```python
# ✅ Правильно - файл автоматически закроется
with open('file.txt', 'r', encoding='utf-8') as f:
    content = f.read()


# ❌ Неправильно - нужно помнить закрыть файл
f = open('file.txt', 'r')
content = f.read()
f.close()  # Легко забыть!
```

### 🎪 5. Используйте распаковку

```python
# ✅ Хорошо
first, *middle, last = [1, 2, 3, 4, 5]
# first = 1, middle = [2, 3, 4], last = 5

name, age, *rest = user_data

# Обмен значений
a, b = b, a
```

### 🚫 6. Избегайте изменяемых значений по умолчанию

```python
# ❌ ОПАСНО - изменяемое значение по умолчанию
def add_item(item, my_list=[]):
    my_list.append(item)
    return my_list

# Проблема: список сохраняется между вызовами!


# ✅ Правильно
def add_item(item, my_list=None):
    if my_list is None:
        my_list = []
    my_list.append(item)
    return my_list
```

### 🎯 7. EAFP vs LBYL

Python-стиль: **EAFP** (Easier to Ask for Forgiveness than Permission)

```python
# ✅ Питоничский способ (EAFP)
try:
    value = my_dict['key']
except KeyError:
    value = None


# ⚠️ Не питоничский способ (LBYL - Look Before You Leap)
if 'key' in my_dict:
    value = my_dict['key']
else:
    value = None
```

---

## Инструменты для проверки стиля

### 🛠️ Автоматические инструменты

1. **flake8** - проверка соответствия PEP 8
   ```bash
   pip install flake8
   flake8 my_script.py
   ```

2. **black** - автоматическое форматирование
   ```bash
   pip install black
   black my_script.py
   ```

3. **pylint** - расширенный анализ кода
   ```bash
   pip install pylint
   pylint my_script.py
   ```

4. **autopep8** - автоисправление по PEP 8
   ```bash
   pip install autopep8
   autopep8 --in-place my_script.py
   ```

---

## Быстрая шпаргалка

### ✅ DO (Делайте так)

- ✅ Используйте 4 пробела для отступов
- ✅ Именуйте переменные `snake_case`
- ✅ Именуйте константы `UPPER_CASE`
- ✅ Именуйте классы `PascalCase`
- ✅ Ограничивайте строки 79 символами
- ✅ Используйте f-strings
- ✅ Документируйте код docstrings
- ✅ Проверяйте None через `is None`
- ✅ Используйте list comprehensions
- ✅ Используйте `with` для файлов

### ❌ DON'T (Не делайте так)

- ❌ Не используйте табуляцию
- ❌ Не используйте служебные слова
- ❌ Не объединяйте импорты в одну строку
- ❌ Не используйте `from module import *`
- ❌ Не сравнивайте с `True`/`False`
- ❌ Не используйте изменяемые значения по умолчанию
- ❌ Не забывайте про пробелы после запятых
- ❌ Не используйте однобуквенные имена (кроме счётчиков)

---

## Полезные ссылки

- [PEP 8 - Style Guide for Python Code](https://peps.python.org/pep-0008/)
- [PEP 257 - Docstring Conventions](https://peps.python.org/pep-0257/)
- [The Zen of Python (PEP 20)](https://peps.python.org/pep-0020/)

```python
import this  # Выведет "Дзен Python"
```

---

**Создано**: 2026  
**Основано на**: PEP 8, PEP 257, лучшие практики Python
