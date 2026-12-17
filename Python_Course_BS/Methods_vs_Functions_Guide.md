# 🐍 Python: Методы vs Функции - Полное руководство

## 📋 Оглавление
1. [Основной вопрос](#основной-вопрос)
2. [Короткий ответ](#короткий-ответ)
3. [Подробное объяснение](#подробное-объяснение)
4. [Три способа вызова](#три-способа-вызова)
5. [Практические примеры](#практические-примеры)
6. [Сравнительная таблица](#сравнительная-таблица)
7. [Когда использовать что](#когда-использовать-что)
8. [Синтаксические тонкости](#синтаксические-тонкости)

---

## Основной вопрос

**Вопрос:** У меня есть встроенные функции, к примеру такие: `name.capitalize()`. 
Вот такая запись `capitalize(name)` она подобна или нет? И почему?

---

## Короткий ответ

**НЕТ**, эти записи **НЕ подобны** и работают по-разному!

- ✅ `name.capitalize()` - это **метод** (работает)
- ❌ `capitalize(name)` - такой **функции не существует** (не работает)
- ✅ `str.capitalize(name)` - альтернативный способ через класс (работает)

---

## Подробное объяснение

### 1️⃣ `name.capitalize()` - это МЕТОД

```python
name = "привет"
result = name.capitalize()  # ✅ Работает
print(result)  # "Привет"
```

**Что это:**
- `capitalize` - это **метод** объекта типа `str`
- Вызывается **через точку** на объекте
- Метод "принадлежит" объекту
- Метод знает, с каким объектом он работает

### 2️⃣ `capitalize(name)` - это попытка вызвать ФУНКЦИЮ

```python
name = "привет"
result = capitalize(name)  # ❌ ОШИБКА!
# NameError: name 'capitalize' is not defined
```

**Почему не работает:**
- Такой **встроенной функции не существует**
- `capitalize` существует только как **метод** строк, не как функция
- Python не знает, что такое `capitalize` без объекта

### 3️⃣ `str.capitalize(name)` - метод через класс

```python
name = "привет"
result = str.capitalize(name)  # ✅ Работает
print(result)  # "Привет"
```

**Что это:**
- Вызов метода напрямую через класс `str`
- Эквивалентно вызову `name.capitalize()`
- Первый аргумент - это объект, на котором вызывается метод

---

## 🔄 Три способа вызова

```python
name = "привет"

# ✅ Способ 1: Метод на объекте (самый распространенный)
result1 = name.capitalize()
print(result1)  # "Привет"

# ✅ Способ 2: Метод через класс
result2 = str.capitalize(name)
print(result2)  # "Привет"

# ❌ Способ 3: Как функция (НЕ работает!)
result3 = capitalize(name)
# NameError: name 'capitalize' is not defined
```

---

## 🎯 В чем разница между методами и функциями?

### **Метод** (вызывается на объекте):

```python
text = "hello"

# Все это МЕТОДЫ:
text.upper()        # ✅ МЕТОД - вызывается на объекте
text.lower()        # ✅ МЕТОД
text.capitalize()   # ✅ МЕТОД
text.title()        # ✅ МЕТОД
text.replace("h", "H")  # ✅ МЕТОД

# Методы списков:
my_list = [1, 2, 3]
my_list.append(4)   # ✅ МЕТОД
my_list.sort()      # ✅ МЕТОД
my_list.reverse()   # ✅ МЕТОД

# Методы словарей:
my_dict = {"a": 1}
my_dict.keys()      # ✅ МЕТОД
my_dict.values()    # ✅ МЕТОД
my_dict.items()     # ✅ МЕТОД
```

### **Функция** (вызывается сама по себе):

```python
# Все это ФУНКЦИИ:
len("hello")        # ✅ ФУНКЦИЯ - принимает аргумент
type("hello")       # ✅ ФУНКЦИЯ
print("hello")      # ✅ ФУНКЦИЯ
str(123)            # ✅ ФУНКЦИЯ - конструктор
int("456")          # ✅ ФУНКЦИЯ - конструктор
max(1, 2, 3)        # ✅ ФУНКЦИЯ
min([1, 2, 3])      # ✅ ФУНКЦИЯ
sum([1, 2, 3])      # ✅ ФУНКЦИЯ

# Функции работают с любыми типами:
len("hello")        # 5
len([1, 2, 3])      # 3
len({"a": 1})       # 1
```

---

## 📊 Сравнительная таблица

| Запись | Тип | Работает? | Результат | Пример |
|--------|-----|-----------|-----------|--------|
| `name.capitalize()` | Метод объекта | ✅ ДА | Правильно | `"hello".capitalize()` → `"Hello"` |
| `str.capitalize(name)` | Метод через класс | ✅ ДА | Правильно | `str.capitalize("hello")` → `"Hello"` |
| `capitalize(name)` | Функция | ❌ НЕТ | NameError | Такой функции не существует |

---

## 💡 Практические примеры

### Методы строк (вызываются на объекте):

```python
text = "python programming"

# Все эти методы вызываются на объекте:
text.upper()                    # "PYTHON PROGRAMMING"
text.lower()                    # "python programming"
text.capitalize()               # "Python programming"
text.title()                    # "Python Programming"
text.replace("python", "PYTHON") # "PYTHON programming"
text.split()                    # ["python", "programming"]
text.startswith("python")       # True
text.endswith("ing")            # True
text.count("p")                 # 2
text.strip()                    # Убирает пробелы
text.find("prog")               # 7
```

### Встроенные функции (вызываются отдельно):

```python
text = "python programming"

# Все это функции:
len(text)           # 18 - длина строки
type(text)          # <class 'str'> - тип объекта
print(text)         # python programming - вывод
str(123)            # "123" - преобразование в строку
int("456")          # 456 - преобразование в число
bool(text)          # True - преобразование в boolean
list(text)          # ['p', 'y', 't', 'h', ...] - список символов
```

---

## 🤔 Почему так устроено?

### Методы - функции, привязанные к объектам:

```python
# Метод знает о своем объекте
name = "hello"
name.upper()  # Метод upper() знает, что работает с "hello"

# Это то же самое, что:
str.upper(name)  # Явно передаем объект
```

**Преимущества методов:**
- Удобный синтаксис (через точку)
- Инкапсуляция (метод работает с данными объекта)
- Специфичность для типа данных

### Функции - независимы и универсальны:

```python
# Функция работает с любым объектом
len("hello")        # 5
len([1, 2, 3])      # 3
len({"a": 1})       # 1
len({1, 2, 3})      # 3

# Одна функция для разных типов
type("hello")       # <class 'str'>
type(123)           # <class 'int'>
type([1, 2])        # <class 'list'>
```

**Преимущества функций:**
- Универсальность (работают с разными типами)
- Простота использования
- Независимость от типа

---

## 🎓 Когда использовать что?

### Используйте методы для:

1. **Операций специфичных для типа данных:**
```python
"hello".upper()         # Для строк
[1, 2, 3].append(4)    # Для списков
{"a": 1}.keys()        # Для словарей
```

2. **Работы с атрибутами объекта:**
```python
class Person:
    def __init__(self, name):
        self.name = name
    
    def greet(self):
        return f"Hello, {self.name}"

person = Person("John")
person.greet()  # Метод использует атрибут self.name
```

### Используйте функции для:

1. **Универсальных операций:**
```python
len(obj)    # Работает с любым объектом, имеющим длину
type(obj)   # Работает с любым объектом
print(obj)  # Работает с любым объектом
```

2. **Преобразований типов:**
```python
str(123)        # Число в строку
int("456")      # Строка в число
list("hello")   # Строка в список
```

3. **Встроенных утилит:**
```python
max(1, 2, 3)
min([1, 2, 3])
sum([1, 2, 3])
sorted([3, 1, 2])
```

---

## Синтаксические тонкости

### ✅ Правильная запись (БЕЗ пробела):

```python
name = "привет"

# ✅ Правильно - нет пробела перед точкой
result = str.capitalize(name)
print(result)  # "Привет"

# ✅ Правильно
result = str.upper(name)
result = str.lower(name)
result = str.title(name)
```

### ❌ Неправильная запись (С пробелом):

```python
# ❌ ОШИБКА - есть пробел после str
result = str. capitalize(name)
# SyntaxError: invalid syntax

# ❌ ОШИБКА - пробел перед точкой
result = name .capitalize()
# SyntaxError: invalid syntax
```

### ❌ Неправильная запись (как функция):

```python
# ❌ ОШИБКА - такой функции не существует
result = capitalize(name)
# NameError: name 'capitalize' is not defined

result = upper(name)
# NameError: name 'upper' is not defined
```

---

## 🔍 Дополнительные примеры

### Все методы строк через два способа:

```python
text = "hello world"

# Способ 1: Метод на объекте
print(text.upper())             # "HELLO WORLD"
print(text.lower())             # "hello world"
print(text.capitalize())        # "Hello world"
print(text.title())             # "Hello World"
print(text.swapcase())          # "HELLO WORLD"
print(text.replace("h", "H"))   # "Hello world"
print(text.split())             # ["hello", "world"]

# Способ 2: Метод через класс (эквивалентно)
print(str.upper(text))          # "HELLO WORLD"
print(str.lower(text))          # "hello world"
print(str.capitalize(text))     # "Hello world"
print(str.title(text))          # "Hello World"
print(str.swapcase(text))       # "HELLO WORLD"
print(str.replace(text, "h", "H"))  # "Hello world"
print(str.split(text))          # ["hello", "world"]

# ❌ Как функция (НЕ работает!)
print(upper(text))              # NameError
print(capitalize(text))         # NameError
```

---

## 💡 Когда использовать `str.capitalize(name)` вместо `name.capitalize()`?

Обычно **редко**, но полезно в некоторых случаях:

### 1. Использование в map(), filter(), sorted():

```python
# Применить capitalize ко всем элементам списка
names = ["иван", "мария", "петр", "анна"]

# ✅ С str.capitalize (элегантно)
capitalized = list(map(str.capitalize, names))
print(capitalized)  # ["Иван", "Мария", "Петр", "Анна"]

# Альтернатива с lambda (менее читабельно)
capitalized = list(map(lambda x: x.capitalize(), names))
```

### 2. Передача метода как функции:

```python
def apply_transformation(text, transform_func):
    """Применяет функцию преобразования к тексту"""
    return transform_func(text)

# ✅ Передаем метод как функцию
result = apply_transformation("hello", str.capitalize)
print(result)  # "Hello"

result = apply_transformation("hello", str.upper)
print(result)  # "HELLO"
```

### 3. Динамический выбор метода:

```python
# Выбор метода на основе условия
operation = "capitalize"  # или "upper", "lower", "title"

text = "hello world"
result = getattr(str, operation)(text)
print(result)  # "Hello world"
```

---

## 📚 Список встроенных функций vs методов

### Встроенные функции Python:

```python
# Работа с типами
type()      # Возвращает тип объекта
isinstance() # Проверяет тип
issubclass() # Проверяет наследование

# Работа с длиной и размером
len()       # Длина объекта
max()       # Максимальное значение
min()       # Минимальное значение
sum()       # Сумма элементов

# Преобразования типов
str()       # В строку
int()       # В целое число
float()     # В дробное число
bool()      # В boolean
list()      # В список
dict()      # В словарь
set()       # В множество
tuple()     # В кортеж

# Работа с итерируемыми объектами
map()       # Применить функцию ко всем элементам
filter()    # Отфильтровать элементы
sorted()    # Отсортировать
enumerate() # Пронумеровать
zip()       # Объединить несколько последовательностей
range()     # Создать диапазон чисел

# Ввод/вывод
print()     # Вывод в консоль
input()     # Ввод с клавиатуры
open()      # Открыть файл

# Другие
abs()       # Абсолютное значение
round()     # Округление
pow()       # Возведение в степень
divmod()    # Деление с остатком
id()        # ID объекта в памяти
help()      # Справка по объекту
dir()       # Список атрибутов объекта
```

### Методы строк:

```python
# Изменение регистра
str.upper()         # ВСЕ В ВЕРХНИЙ РЕГИСТР
str.lower()         # все в нижний регистр
str.capitalize()    # Первая буква заглавная
str.title()         # Каждое Слово С Заглавной
str.swapcase()      # МеНяЕт РеГиСтР

# Поиск и проверка
str.find()          # Найти подстроку (индекс)
str.index()         # Найти подстроку (ошибка если нет)
str.count()         # Подсчитать вхождения
str.startswith()    # Начинается ли с...
str.endswith()      # Заканчивается ли на...

# Проверки типа символов
str.isalpha()       # Только буквы?
str.isdigit()       # Только цифры?
str.isalnum()       # Буквы или цифры?
str.isspace()       # Только пробелы?
str.isupper()       # Все в верхнем регистре?
str.islower()       # Все в нижнем регистре?

# Изменение строки
str.replace()       # Заменить подстроку
str.strip()         # Убрать пробелы с краев
str.lstrip()        # Убрать пробелы слева
str.rstrip()        # Убрать пробелы справа
str.split()         # Разбить на список
str.join()          # Объединить список в строку

# Форматирование
str.center()        # Выровнять по центру
str.ljust()         # Выровнять по левому краю
str.rjust()         # Выровнять по правому краю
str.zfill()         # Заполнить нулями слева
```

---

## ✅ Итоговое резюме

### Ключевые моменты:

1. **`name.capitalize()`** - это **метод** (самый распространенный способ)
   - ✅ Работает
   - Синтаксис: `объект.метод()`

2. **`str.capitalize(name)`** - это **метод через класс** (альтернативный способ)
   - ✅ Работает
   - Синтаксис: `класс.метод(объект)`
   - Полезно для map(), filter(), передачи как функции

3. **`capitalize(name)`** - это попытка вызвать **функцию**
   - ❌ НЕ работает
   - Такой встроенной функции не существует
   - Получите NameError

### Главное правило:

**Методы вызываются НА объекте через точку:**
```python
объект.метод()
```

**Функции вызываются отдельно:**
```python
функция(объект)
```

### Важно помнить:

- После имени класса (`str`) **НЕТ пробела** перед точкой: `str.capitalize(name)` ✅
- `capitalize()` существует только как метод, не как функция
- Большинство операций со строками - это методы, не функции
- Универсальные операции (`len`, `type`, `print`) - это функции

---

## 🎯 Практическое задание

Попробуйте самостоятельно:

```python
# Задание 1: Исправьте ошибки
text = "python programming"

# ❌ Исправьте:
# result = capitalize(text)
# Правильно: 
result = text.capitalize()
# или:
result = str.capitalize(text)

# Задание 2: Примените upper() ко всем словам
words = ["hello", "world", "python"]
# Ваше решение:
upper_words = list(map(str.upper, words))
print(upper_words)  # ["HELLO", "WORLD", "PYTHON"]

# Задание 3: Создайте функцию, которая применяет любой метод
def apply_string_method(text, method_name):
    method = getattr(str, method_name)
    return method(text)

print(apply_string_method("hello", "upper"))      # "HELLO"
print(apply_string_method("HELLO", "lower"))      # "hello"
print(apply_string_method("hello world", "title")) # "Hello World"
```

---

## 📖 Дополнительные ресурсы

### Официальная документация Python:
- [Built-in Functions](https://docs.python.org/3/library/functions.html)
- [String Methods](https://docs.python.org/3/library/stdtypes.html#string-methods)
- [Data Model](https://docs.python.org/3/reference/datamodel.html)

### Полезные ссылки:
- Документация по методам строк
- Документация по встроенным функциям
- Python Tutorial на официальном сайте

---

**Автор**: AI Assistant  
**Дата**: Декабрь 2025  
**Тема**: Python - Методы vs Функции  
**Версия**: 1.0

---

Надеюсь, это руководство полностью прояснило разницу между методами и функциями в Python! 🐍✨

