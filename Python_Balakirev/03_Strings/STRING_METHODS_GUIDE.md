# 📝 Полное руководство по методам строк в Python

## 📚 Содержание

1. [Методы изменения регистра](#1-методы-изменения-регистра)
2. [Методы поиска и проверки](#2-методы-поиска-и-проверки)
3. [Методы проверки типа содержимого](#3-методы-проверки-типа-содержимого)
4. [Методы удаления пробелов](#4-методы-удаления-пробелов)
5. [Методы выравнивания и заполнения](#5-методы-выравнивания-и-заполнения)
6. [Методы замены и разделения](#6-методы-замены-и-разделения)
7. [Методы объединения](#7-методы-объединения)
8. [Методы кодирования](#8-методы-кодирования)
9. [Срезы строк](#9-срезы-строк)
10. [F-строки и форматирование](#10-f-строки-и-форматирование)
11. [Практические примеры](#11-практические-примеры)

---

## 1. Методы изменения регистра

### `upper()` - Верхний регистр
Преобразует все буквы в верхний регистр.

```python
text = "Привет, Мир!"
print(text.upper())  # "ПРИВЕТ, МИР!"
```

### `lower()` - Нижний регистр
Преобразует все буквы в нижний регистр.

```python
text = "PYTHON"
print(text.lower())  # "python"
```

### `capitalize()` - Первая буква заглавная
Делает первую букву заглавной, остальные строчными.

```python
text = "python программирование"
print(text.capitalize())  # "Python программирование"
```

### `title()` - Заглавная буква в каждом слове
Каждое слово начинается с заглавной буквы.

```python
text = "привет мир python"
print(text.title())  # "Привет Мир Python"
```

### `swapcase()` - Инверсия регистра
Меняет регистр всех букв на противоположный.

```python
text = "Python 3.0"
print(text.swapcase())  # "pYTHON 3.0"
```

### `casefold()` - Агрессивное приведение к нижнему регистру
Более мощное, чем `lower()`. Используется для сравнений без учёта регистра.

```python
german = "Straße"
print(german.lower())     # "straße"
print(german.casefold())  # "strasse" (ß → ss)
```

---

## 2. Методы поиска и проверки

### `find(sub, start, end)` - Поиск подстроки
Возвращает индекс первого вхождения или -1, если не найдено.

```python
text = "Python - мощный язык"
print(text.find("мощный"))  # 9
print(text.find("Java"))    # -1
```

### `rfind(sub, start, end)` - Поиск с конца
Ищет последнее вхождение подстроки.

```python
text = "один два один три один"
print(text.rfind("один"))  # 17 (последнее вхождение)
```

### `index(sub, start, end)` - Поиск с ошибкой
Как `find()`, но выбрасывает `ValueError`, если не найдено.

```python
text = "Python"
print(text.index("th"))  # 2
# text.index("Java")     # ValueError!
```

### `count(sub, start, end)` - Подсчёт вхождений
Считает количество непересекающихся вхождений подстроки.

```python
text = "banana"
print(text.count("a"))   # 3
print(text.count("an"))  # 2
```

### `startswith(prefix, start, end)` - Проверка начала
Проверяет, начинается ли строка с заданной подстроки.

```python
url = "https://example.com"
print(url.startswith("https://"))  # True
print(url.startswith("http://"))   # False
```

### `endswith(suffix, start, end)` - Проверка конца
Проверяет, заканчивается ли строка заданной подстрокой.

```python
filename = "document.pdf"
print(filename.endswith(".pdf"))   # True
print(filename.endswith(".docx"))  # False
```

---

## 3. Методы проверки типа содержимого

### `isalpha()` - Только буквы
Возвращает `True`, если все символы - буквы.

```python
print("Python".isalpha())    # True
print("Python3".isalpha())   # False (есть цифра)
print("Hello World".isalpha())  # False (есть пробел)
```

### `isdigit()` - Только цифры
Возвращает `True`, если все символы - цифры.

```python
print("12345".isdigit())   # True
print("123.45".isdigit())  # False (есть точка)
```

### `isalnum()` - Буквы и/или цифры
Возвращает `True`, если все символы - буквы или цифры.

```python
print("Python3".isalnum())    # True
print("Python 3".isalnum())   # False (есть пробел)
```

### `isspace()` - Только пробельные символы
Проверяет, состоит ли строка только из пробелов, табуляций, переводов строк.

```python
print("   ".isspace())   # True
print(" a ".isspace())   # False
```

### `isupper()` - Все буквы в верхнем регистре
```python
print("PYTHON".isupper())      # True
print("Python".isupper())      # False
print("PYTHON 3".isupper())    # True (цифры и пробелы не учитываются)
```

### `islower()` - Все буквы в нижнем регистре
```python
print("python".islower())      # True
print("Python".islower())      # False
print("python 3".islower())    # True
```

### `istitle()` - Формат заголовка
Проверяет, начинается ли каждое слово с заглавной буквы.

```python
print("Hello World".istitle())  # True
print("Hello world".istitle())  # False
```

### `isdecimal()` - Десятичные цифры
Только символы 0-9.

```python
print("123".isdecimal())   # True
print("½".isdecimal())     # False
```

### `isnumeric()` - Числовые символы
Включает дроби, римские цифры и другие числовые символы.

```python
print("123".isnumeric())   # True
print("½".isnumeric())     # True
print("Ⅳ".isnumeric())     # True (римская 4)
```

### `isidentifier()` - Валидный идентификатор Python
Проверяет, может ли строка быть именем переменной.

```python
print("variable_name".isidentifier())  # True
print("2variable".isidentifier())      # False (начинается с цифры)
print("for".isidentifier())            # True (но это ключевое слово!)
```

### `isprintable()` - Печатаемые символы
Проверяет, все ли символы можно распечатать.

```python
print("Hello".isprintable())     # True
print("Hello\n".isprintable())   # False (\n не печатается)
```

### `isascii()` - Только ASCII
Проверяет, все ли символы из ASCII таблицы.

```python
print("Hello".isascii())    # True
print("Привет".isascii())   # False
```

---

## 4. Методы удаления пробелов

### `strip(chars)` - Удаление с обеих сторон
Удаляет указанные символы (по умолчанию пробелы) с начала и конца строки.

```python
text = "   Python   "
print(text.strip())  # "Python"

url = "https://example.com///"
print(url.strip('/'))  # "https://example.com"
```

### `lstrip(chars)` - Удаление слева
```python
text = "   Python   "
print(text.lstrip())  # "Python   "
```

### `rstrip(chars)` - Удаление справа
```python
text = "   Python   "
print(text.rstrip())  # "   Python"
```

---

## 5. Методы выравнивания и заполнения

### `center(width, fillchar)` - Выравнивание по центру
```python
text = "Python"
print(text.center(20))        # "       Python       "
print(text.center(20, '*'))   # "*******Python*******"
```

### `ljust(width, fillchar)` - Выравнивание по левому краю
```python
text = "Python"
print(text.ljust(20))         # "Python              "
print(text.ljust(20, '-'))    # "Python--------------"
```

### `rjust(width, fillchar)` - Выравнивание по правому краю
```python
text = "Python"
print(text.rjust(20))         # "              Python"
print(text.rjust(20, '0'))    # "00000000000000Python"
```

### `zfill(width)` - Заполнение нулями
Специально для чисел. Сохраняет знак.

```python
print("42".zfill(5))      # "00042"
print("-42".zfill(5))     # "-0042" (минус в начале)
print("3.14".zfill(6))    # "003.14"
```

---

## 6. Методы замены и разделения

### `replace(old, new, count)` - Замена подстроки
```python
text = "Python - лучший язык"
print(text.replace("Python", "JavaScript"))
# "JavaScript - лучший язык"

# Ограничение количества замен
text = "раз два раз три раз"
print(text.replace("раз", "ONE", 2))  # "ONE два ONE три раз"
```

### `split(sep, maxsplit)` - Разделение на список
```python
text = "Python это круто"
print(text.split())  # ['Python', 'это', 'круто']

csv = "яблоко,банан,апельсин"
print(csv.split(','))  # ['яблоко', 'банан', 'апельсин']

# Ограничение количества разделений
text = "один два три четыре"
print(text.split(' ', 2))  # ['один', 'два', 'три четыре']
```

### `rsplit(sep, maxsplit)` - Разделение с конца
```python
text = "один два три четыре"
print(text.rsplit(' ', 2))  # ['один два', 'три', 'четыре']
```

### `splitlines(keepends)` - Разделение по строкам
```python
text = "Первая\nВторая\nТретья"
print(text.splitlines())  # ['Первая', 'Вторая', 'Третья']

# Сохранить переводы строк
print(text.splitlines(True))  # ['Первая\n', 'Вторая\n', 'Третья']
```

### `partition(sep)` - Разделение на 3 части
Разделяет на: (до_сепаратора, сепаратор, после_сепаратора).

```python
text = "Python - лучший язык"
before, sep, after = text.partition('-')
print(before)  # "Python "
print(sep)     # "-"
print(after)   # " лучший язык"
```

### `rpartition(sep)` - Разделение с конца
```python
url = "https://example.com/path/to/file.html"
path, sep, file = url.rpartition('/')
print(path)  # "https://example.com/path/to"
print(file)  # "file.html"
```

---

## 7. Методы объединения

### `join(iterable)` - Объединение элементов
```python
words = ['Python', 'это', 'круто']
print(' '.join(words))    # "Python это круто"
print('-'.join(words))    # "Python-это-круто"
print(', '.join(words))   # "Python, это, круто"

# Объединение символов
chars = ['H', 'e', 'l', 'l', 'o']
print(''.join(chars))     # "Hello"
```

---

## 8. Методы кодирования

### `encode(encoding, errors)` - Преобразование в байты
```python
text = "Привет"
print(text.encode('utf-8'))    # b'\xd0\x9f\xd1\x80...'
print(text.encode('cp1251'))   # другая кодировка
```

### `decode(encoding, errors)` - Преобразование из байтов
```python
bytes_text = b'\xd0\x9f\xd1\x80\xd0\xb8\xd0\xb2\xd0\xb5\xd1\x82'
print(bytes_text.decode('utf-8'))  # "Привет"
```

---

## 9. Срезы строк

### Базовый синтаксис: `string[start:end:step]`

```python
text = "Python Programming"

# Получение подстроки
print(text[0:6])    # "Python"
print(text[7:])     # "Programming"
print(text[:6])     # "Python"
print(text[-11:])   # "Programming"

# С шагом
print(text[::2])    # "Pto rgamn" (каждый второй)
print(text[::3])    # "Ph oamn" (каждый третий)

# Переворот строки
print(text[::-1])   # "gnimmargorP nohtyP"
```

### Практические примеры срезов

```python
# Первые 5 символов
print(text[:5])

# Последние 5 символов
print(text[-5:])

# Все, кроме первых 3
print(text[3:])

# Все, кроме последних 3
print(text[:-3])

# С 3-го по 8-й символ
print(text[3:8])
```

---

## 10. F-строки и форматирование

### Базовое использование
```python
name = "Иван"
age = 25
print(f"Меня зовут {name}, мне {age} лет")
# "Меня зовут Иван, мне 25 лет"
```

### Форматирование чисел
```python
pi = 3.14159265359

print(f"{pi:.2f}")    # "3.14" (2 знака после запятой)
print(f"{pi:.5f}")    # "3.14159"
print(f"{pi:10.2f}")  # "      3.14" (ширина 10)
```

### Выравнивание
```python
name = "Python"

print(f"{name:>10}")   # "    Python" (вправо)
print(f"{name:<10}")   # "Python    " (влево)
print(f"{name:^10}")   # "  Python  " (центр)
```

### Заполнение
```python
name = "Python"
num = 42

print(f"{name:*^15}")  # "****Python*****"
print(f"{num:05d}")    # "00042"
```

### Вычисления внутри f-строк
```python
x, y = 10, 20
print(f"{x} + {y} = {x + y}")  # "10 + 20 = 30"
print(f"Квадрат {x} = {x**2}") # "Квадрат 10 = 100"
```

### Вызов методов
```python
text = "python"
print(f"Верхний регистр: {text.upper()}")
# "Верхний регистр: PYTHON"
```

### Форматирование даты
```python
from datetime import datetime
now = datetime.now()
print(f"Сейчас: {now:%Y-%m-%d %H:%M:%S}")
```

### Форматирование в старом стиле (для справки)
```python
# % форматирование
print("Привет, %s!" % "Мир")
print("Число: %d, Float: %.2f" % (42, 3.14159))

# str.format()
print("Привет, {}!".format("Мир"))
print("Число: {}, Float: {:.2f}".format(42, 3.14159))
```

---

## 11. Практические примеры

### Пример 1: Проверка email
```python
def is_valid_email(email):
    return '@' in email and email.count('@') == 1 and '.' in email.split('@')[1]

print(is_valid_email("test@example.com"))  # True
print(is_valid_email("invalid.email"))     # False
```

### Пример 2: Очистка строки
```python
def clean_string(text):
    """Удаляет лишние пробелы"""
    return ' '.join(text.split())

messy = "  Много    лишних     пробелов  "
print(clean_string(messy))  # "Много лишних пробелов"
```

### Пример 3: Проверка пароля
```python
def check_password(password):
    """Проверка надёжности пароля"""
    has_upper = any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_length = len(password) >= 8
    
    return all([has_upper, has_lower, has_digit, has_length])

print(check_password("Pass123"))   # False (менее 8 символов)
print(check_password("Password1"))  # True
```

### Пример 4: snake_case → camelCase
```python
def snake_to_camel(text):
    words = text.split('_')
    return words[0] + ''.join(word.capitalize() for word in words[1:])

print(snake_to_camel("my_variable_name"))  # "myVariableName"
```

### Пример 5: Сокращение текста
```python
def truncate(text, length, suffix='...'):
    """Сократить текст до указанной длины"""
    if len(text) <= length:
        return text
    return text[:length - len(suffix)].rstrip() + suffix

long_text = "Это очень длинный текст"
print(truncate(long_text, 15))  # "Это очень..."
```

### Пример 6: Проверка палиндрома
```python
def is_palindrome(text):
    """Проверка палиндрома"""
    cleaned = text.lower().replace(' ', '')
    return cleaned == cleaned[::-1]

print(is_palindrome("А роза упала на лапу Азора"))  # True
print(is_palindrome("Привет"))                      # False
```

### Пример 7: Извлечение чисел
```python
def extract_numbers(text):
    """Извлечь все числа из строки"""
    return [int(word) for word in text.split() if word.isdigit()]

text = "У меня 5 яблок и 3 банана"
print(extract_numbers(text))  # [5, 3]
```

### Пример 8: Аббревиатура
```python
def create_acronym(text):
    """Создать аббревиатуру"""
    return ''.join(word[0].upper() for word in text.split() if word)

print(create_acronym("объектно ориентированное программирование"))
# "ООП"
```

### Пример 9: Цензура слов
```python
def censor_word(text, word):
    """Заменить слово звёздочками"""
    return text.replace(word, '*' * len(word))

print(censor_word("это плохое слово", "плохое"))
# "это ****** слово"
```

### Пример 10: Удаление HTML тегов (простое)
```python
def remove_html_tags(text):
    """Простое удаление HTML тегов"""
    result = []
    skip = False
    for char in text:
        if char == '<':
            skip = True
        elif char == '>':
            skip = False
        elif not skip:
            result.append(char)
    return ''.join(result)

html = "<p>Привет, <b>мир</b>!</p>"
print(remove_html_tags(html))  # "Привет, мир!"
```

---

## 📊 Таблица сравнения методов

| Метод | Возвращает | Изменяет строку? |
|-------|-----------|------------------|
| `upper()` | str | Нет |
| `lower()` | str | Нет |
| `strip()` | str | Нет |
| `split()` | list | - |
| `join()` | str | - |
| `replace()` | str | Нет |
| `find()` | int | - |
| `count()` | int | - |
| `startswith()` | bool | - |
| `isdigit()` | bool | - |

**Важно:** Строки в Python **неизменяемы** (immutable)! Все методы возвращают **новую строку**, не изменяя оригинал.

---

## 💡 Полезные советы

### 1. Строки неизменяемы
```python
text = "Python"
text.upper()  # Возвращает новую строку
print(text)   # "Python" (оригинал не изменился!)

# Правильно:
text = text.upper()
print(text)  # "PYTHON"
```

### 2. Цепочки методов
```python
text = "  PYTHON PROGRAMMING  "
result = text.strip().lower().replace(' ', '_')
print(result)  # "python_programming"
```

### 3. Проверка пустой строки
```python
text = "   "
if text.strip():
    print("Непустая")
else:
    print("Пустая или только пробелы")
```

### 4. Безопасное использование split()
```python
# Плохо:
name = "Иван Петров"
first, last = name.split()  # Что если три слова?

# Лучше:
parts = name.split()
first = parts[0]
last = parts[-1] if len(parts) > 1 else ""
```

### 5. Использование in для проверки
```python
# Проще, чем find()
if "python" in text.lower():
    print("Содержит Python")
```

---

## 🎯 Заключение

Методы строк в Python - мощный инструмент для обработки текста. Основные моменты:

✅ Строки **неизменяемы** - методы возвращают новые строки  
✅ Используйте **f-строки** для форматирования (Python 3.6+)  
✅ Методы проверки (`is*`) возвращают **bool**  
✅ Методы поиска возвращают **int** (индекс или -1)  
✅ **Цепочки методов** делают код компактнее  

---

**Запустите `string.py` для просмотра всех примеров в действии!**

```bash
python String/string.py
```
