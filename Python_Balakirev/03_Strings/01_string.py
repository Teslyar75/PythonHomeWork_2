"""
Методы работы со строками в Python
Подробные примеры всех основных строковых методов
"""

rasdelitel = "─" * 70
print(rasdelitel)
print("МЕТОДЫ РАБОТЫ СО СТРОКАМИ В PYTHON")
print(rasdelitel)

# ========== 1. МЕТОДЫ ИЗМЕНЕНИЯ РЕГИСТРА ==========
print("\n1. МЕТОДЫ ИЗМЕНЕНИЯ РЕГИСТРА")
print(rasdelitel)

text = "Привет, Мир! Hello, World!"

# upper() - преобразование в верхний регистр
print(f"upper(): '{text.upper()}'")

# lower() - преобразование в нижний регистр
print(f"lower(): '{text.lower()}'")

# capitalize() - первая буква заглавная, остальные строчные
print(f"capitalize(): '{text.capitalize()}'")

# title() - каждое слово с заглавной буквы
print(f"title(): '{text.title()}'")

# swapcase() - инверсия регистра
print(f"swapcase(): '{text.swapcase()}'")

# casefold() - более агрессивное приведение к нижнему регистру (для сравнений)
german = "Straße"  # немецкая буква ß
print(f"casefold(): '{german.casefold()}'")  # преобразует ß в ss


# ========== 2. МЕТОДЫ ПОИСКА И ПРОВЕРКИ ==========
print("\n2. МЕТОДЫ ПОИСКА И ПРОВЕРКИ")
print(rasdelitel)

text2 = "Python - это мощный язык программирования"

# find() - поиск подстроки (возвращает индекс или -1)
print(f"find('мощный'): {text2.find('мощный')}")
print(f"find('Java'): {text2.find('Java')}")  # -1, если не найдено

# rfind() - поиск с конца
text3 = "один два один три один"
print(f"rfind('один'): {text3.rfind('один')}")  # последнее вхождение

# index() - как find(), но выбрасывает ошибку, если не найдено
print(f"index('мощный'): {text2.index('мощный')}")

# rindex() - index() с конца
print(f"rindex('один'): {text3.rindex('один')}")

# count() - количество вхождений подстроки
print(f"count('один'): {text3.count('один')}")
print(f"count('а'): {text2.count('а')}")

# startswith() - проверка начала строки
print(f"startswith('Python'): {text2.startswith('Python')}")
print(f"startswith('Java'): {text2.startswith('Java')}")

# endswith() - проверка конца строки
print(f"endswith('программирования'): {text2.endswith('программирования')}")

# Можно указать диапазон для проверки
print(f"startswith('это', 9, 12): {text2.startswith('это', 9, 12)}")


# ========== 3. МЕТОДЫ ПРОВЕРКИ ТИПА СОДЕРЖИМОГО ==========
print("\n3. МЕТОДЫ ПРОВЕРКИ ТИПА СОДЕРЖИМОГО")
print(rasdelitel)

# isalpha() - только буквы
print(f"'Python'.isalpha(): {'Python'.isalpha()}")
print(f"'Python3'.isalpha(): {'Python3'.isalpha()}")

# isdigit() - только цифры
print(f"'12345'.isdigit(): {'12345'.isdigit()}")
print(f"'123a45'.isdigit(): {'123a45'.isdigit()}")

# isalnum() - буквы и/или цифры
print(f"'Python3'.isalnum(): {'Python3'.isalnum()}")
print(f"'Python 3'.isalnum(): {'Python 3'.isalnum()}")  # пробел - не буква и не цифра

# isspace() - только пробельные символы
print(f"'   '.isspace(): {'   '.isspace()}")
print(f"' a '.isspace(): {' a '.isspace()}")

# isupper() - все буквы в верхнем регистре
print(f"'PYTHON'.isupper(): {'PYTHON'.isupper()}")
print(f"'Python'.isupper(): {'Python'.isupper()}")

# islower() - все буквы в нижнем регистре
print(f"'python'.islower(): {'python'.islower()}")
print(f"'Python'.islower(): {'Python'.islower()}")

# istitle() - каждое слово начинается с заглавной буквы
print(f"'Hello World'.istitle(): {'Hello World'.istitle()}")
print(f"'Hello world'.istitle(): {'Hello world'.istitle()}")

# isdecimal() - десятичные цифры
print(f"'123'.isdecimal(): {'123'.isdecimal()}")
print(f"'12.5'.isdecimal(): {'12.5'.isdecimal()}")

# isnumeric() - числовые символы (включая дроби, римские цифры)
print(f"'123'.isnumeric(): {'123'.isnumeric()}")
print(f"'12.5'.isnumeric(): {'12.5'.isnumeric()}")

# isidentifier() - может ли строка быть идентификатором Python
print(f"'variable_name'.isidentifier(): {'variable_name'.isidentifier()}")
print(f"'2variable'.isidentifier(): {'2variable'.isidentifier()}")

# isprintable() - все символы печатаемые
print(f"'Hello'.isprintable(): {'Hello'.isprintable()}")
print(f"'Hello\\n'.isprintable(): {'Hello\n'.isprintable()}")  # \n не печатаемый

# isascii() - только ASCII символы (Python 3.7+)
print(f"'Hello'.isascii(): {'Hello'.isascii()}")
print(f"'Привет'.isascii(): {'Привет'.isascii()}")


# ========== 4. МЕТОДЫ УДАЛЕНИЯ ПРОБЕЛОВ ==========
print("\n4. МЕТОДЫ УДАЛЕНИЯ ПРОБЕЛОВ")
print(rasdelitel)

spaced = "   Python   "

# strip() - удалить пробелы с обеих сторон
print(f"strip(): '{spaced.strip()}'")

# lstrip() - удалить пробелы слева
print(f"lstrip(): '{spaced.lstrip()}'")

# rstrip() - удалить пробелы справа
print(f"rstrip(): '{spaced.rstrip()}'")

# Можно указать символы для удаления
url = "https://example.com///"
print(f"rstrip('/'): '{url.rstrip('/')}'")

chars = "...Python!!!"
print(f"strip('.!'): '{chars.strip('.!')}'")


# ========== 5. МЕТОДЫ ВЫРАВНИВАНИЯ И ЗАПОЛНЕНИЯ ==========
print("\n5. МЕТОДЫ ВЫРАВНИВАНИЯ И ЗАПОЛНЕНИЯ")
print(rasdelitel)

text4 = "Python"

# center() - выравнивание по центру
print(f"center(20): '{text4.center(20)}'")
print(f"center(20, '*'): '{text4.center(20, '*')}'")

# ljust() - выравнивание по левому краю
print(f"ljust(20): '{text4.ljust(20)}'")
print(f"ljust(20, '-'): '{text4.ljust(20, '-')}'")

# rjust() - выравнивание по правому краю
print(f"rjust(20): '{text4.rjust(20)}'")
print(f"rjust(20, '0'): '{text4.rjust(20, '0')}'")

# zfill() - заполнение нулями слева (для чисел)
number = "42"
print(f"zfill(5): '{number.zfill(5)}'")
negative = "-42"
print(f"zfill(5) с минусом: '{negative.zfill(5)}'")  # минус остаётся в начале


# ========== 6. МЕТОДЫ ЗАМЕНЫ И РАЗДЕЛЕНИЯ ==========
print("\n6. МЕТОДЫ ЗАМЕНЫ И РАЗДЕЛЕНИЯ")
print(rasdelitel)

text5 = "Python - лучший язык программирования"

# replace() - замена подстроки
print(f"replace('Python', 'JavaScript'): '{text5.replace('Python', 'JavaScript')}'")
print(f"replace(' ', '_'): '{text5.replace(' ', '_')}'")

# Можно указать максимальное количество замен
text6 = "раз два раз три раз"
print(f"replace('раз', 'ONE', 2): '{text6.replace('раз', 'ONE', 2)}'")

# split() - разделение строки на список
words = text5.split()  # по умолчанию - по пробелам
print(f"split(): {words}")

csv = "яблоко,банан,апельсин"
fruits = csv.split(',')
print(f"split(','): {fruits}")

# Можно ограничить количество разделений
text7 = "один два три четыре пять"
print(f"split(' ', 2): {text7.split(' ', 2)}")  # максимум 2 разделения

# rsplit() - разделение с конца
print(f"rsplit(' ', 2): {text7.rsplit(' ', 2)}")

# splitlines() - разделение по переводам строк
multiline = "Первая строка\nВторая строка\nТретья строка"
lines = multiline.splitlines()
print(f"splitlines(): {lines}")

# partition() - разделение на 3 части (до, сепаратор, после)
before, sep, after = text5.partition('-')
print(f"partition('-'): ('{before}', '{sep}', '{after}')")

# rpartition() - partition() с конца
url2 = "https://example.com/path/to/file.html"
path, sep, file = url2.rpartition('/')
print(f"rpartition('/'): path='{path}', file='{file}'")


# ========== 7. МЕТОДЫ ОБЪЕДИНЕНИЯ ==========
print("\n7. МЕТОДЫ ОБЪЕДИНЕНИЯ")
print(rasdelitel)

# join() - объединение элементов в строку
words_list = ['Python', 'это', 'круто']
result = ' '.join(words_list)
print(f"' '.join(): '{result}'")

# Разные разделители
print(f"'-'.join(): '{'-'.join(words_list)}'")
print(f"', '.join(): '{', '.join(words_list)}'")

# Можно объединять символы
chars_list = ['H', 'e', 'l', 'l', 'o']
print(f"''.join(chars): '{''.join(chars_list)}'")


# ========== 8. МЕТОДЫ КОДИРОВАНИЯ ==========
print("\n8. МЕТОДЫ КОДИРОВАНИЯ")
print(rasdelitel)

text8 = "Привет"

# encode() - преобразование в байты
encoded = text8.encode('utf-8')
print(f"encode('utf-8'): {encoded}")

# decode() работает с байтами
decoded = encoded.decode('utf-8')
print(f"decode('utf-8'): '{decoded}'")

# Разные кодировки
print(f"encode('cp1251'): {text8.encode('cp1251')}")
print(f"encode('utf-16'): {text8.encode('utf-16')}")


# ========== 9. МЕТОДЫ ТАБУЛЯЦИИ И ФОРМАТИРОВАНИЯ ==========
print("\n9. МЕТОДЫ ТАБУЛЯЦИИ И ФОРМАТИРОВАНИЯ")
print(rasdelitel)

# expandtabs() - замена табуляции на пробелы
tabbed = "Имя:\tИван\tВозраст:\t25"
print(f"expandtabs(): '{tabbed.expandtabs()}'")
print(f"expandtabs(4): '{tabbed.expandtabs(4)}'")

# format() - форматирование строки
template = "Меня зовут {name}, мне {age} лет"
print(f"format(): '{template.format(name='Иван', age=25)}'")

# format_map() - форматирование словарём
data = {'name': 'Мария', 'age': 30}
print(f"format_map(): '{template.format_map(data)}'")


# ========== 10. СПЕЦИАЛЬНЫЕ МЕТОДЫ ==========
print("\n10. СПЕЦИАЛЬНЫЕ МЕТОДЫ")
print(rasdelitel)

# maketrans() и translate() - замена символов по таблице
text9 = "hello world"
translation_table = str.maketrans('helo', '4310')
print(f"translate(): '{text9.translate(translation_table)}'")

# Можно удалять символы
translation_table2 = str.maketrans('', '', 'aeiou')  # удалить гласные
print(f"translate(удалить гласные): '{text9.translate(translation_table2)}'")

# removeprefix() - удалить префикс (Python 3.9+)
if hasattr(str, 'removeprefix'):
    url3 = "https://example.com"
    print(f"removeprefix('https://'): '{url3.removeprefix('https://')}'")

# removesuffix() - удалить суффикс (Python 3.9+)
if hasattr(str, 'removesuffix'):
    filename = "document.txt"
    print(f"removesuffix('.txt'): '{filename.removesuffix('.txt')}'")


# ========== 11. ПРАКТИЧЕСКИЕ ПРИМЕРЫ ==========
print("\n11. ПРАКТИЧЕСКИЕ ПРИМЕРЫ")
print(rasdelitel)

# Пример 1: Проверка email
def is_valid_email_simple(email):
    """Простая проверка email"""
    return '@' in email and email.count('@') == 1 and '.' in email.split('@')[1]

print(f"is_valid_email('test@example.com'): {is_valid_email_simple('test@example.com')}")
print(f"is_valid_email('invalid.email'): {is_valid_email_simple('invalid.email')}")

# Пример 2: Извлечение имени файла без расширения
def get_filename_without_extension(path):
    """Получить имя файла без расширения"""
    filename = path.split('/')[-1]  # получить имя файла
    if '.' in filename:
        return filename.rsplit('.', 1)[0]  # удалить расширение
    return filename

print(f"get_filename: '{get_filename_without_extension('path/to/document.pdf')}'")

# Пример 3: Очистка строки от лишних пробелов
def clean_string(text):
    """Удалить лишние пробелы"""
    return ' '.join(text.split())

messy = "  Много    лишних     пробелов  "
print(f"clean_string: '{clean_string(messy)}'")

# Пример 4: Проверка пароля
def check_password_strength(password):
    """Проверка надёжности пароля"""
    has_upper = any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_length = len(password) >= 8
    
    return all([has_upper, has_lower, has_digit, has_length])

print(f"check_password('Pass123'): {check_password_strength('Pass123')}")
print(f"check_password('password'): {check_password_strength('password')}")

# Пример 5: Преобразование snake_case в camelCase
def snake_to_camel(text):
    """Преобразовать snake_case в camelCase"""
    words = text.split('_')
    return words[0] + ''.join(word.capitalize() for word in words[1:])

print(f"snake_to_camel('my_variable_name'): '{snake_to_camel('my_variable_name')}'")

# Пример 6: Подсчёт слов в тексте
def count_words(text):
    """Подсчёт количества слов"""
    return len(text.split())

sample_text = "Python - это мощный язык программирования"
print(f"count_words: {count_words(sample_text)} слов")

# Пример 7: Цензура слов
def censor_word(text, word):
    """Заменить слово на звёздочки"""
    return text.replace(word, '*' * len(word))

print(f"censor_word: '{censor_word('это плохое слово', 'плохое')}'")

# Пример 8: Сокращение длинного текста
def truncate(text, length, suffix='...'):
    """Сократить текст до указанной длины"""
    if len(text) <= length:
        return text
    return text[:length - len(suffix)].rstrip() + suffix

long_text = "Это очень длинный текст, который нужно сократить"
print(f"truncate(20): '{truncate(long_text, 20)}'")

# Пример 9: Извлечение чисел из строки
def extract_numbers(text):
    """Извлечь все числа из строки"""
    return [int(word) for word in text.split() if word.isdigit()]

text_with_nums = "У меня 5 яблок и 3 банана, всего 8 фруктов"
print(f"extract_numbers: {extract_numbers(text_with_nums)}")

# Пример 10: Создание аббревиатуры
def create_acronym(text):
    """Создать аббревиатуру из первых букв слов"""
    return ''.join(word[0].upper() for word in text.split() if word)

phrase = "объектно ориентированное программирование"
print(f"create_acronym: '{create_acronym(phrase)}'")


# ========== 12. СРЕЗЫ СТРОК ==========
print("\n12. РАБОТА СО СРЕЗАМИ")
print(rasdelitel)

text10 = "Python Programming"

# Получение подстроки
print(f"text10[0:6]: '{text10[0:6]}'")  # первые 6 символов
print(f"text10[7:]: '{text10[7:]}'")    # с 7-го до конца
print(f"text10[:6]: '{text10[:6]}'")    # от начала до 6-го
print(f"text10[-11:]: '{text10[-11:]}'")  # последние 11 символов

# Срезы с шагом
print(f"text10[::2]: '{text10[::2]}'")   # каждый второй символ
print(f"text10[::-1]: '{text10[::-1]}'") # переворот строки

# Проверка палиндрома
def is_palindrome(text):
    """Проверка, является ли строка палиндромом"""
    cleaned = text.lower().replace(' ', '')
    return cleaned == cleaned[::-1]

print(f"is_palindrome('А роза упала на лапу Азора'): {is_palindrome('А роза упала на лапу Азора')}")


# ========== 13. F-СТРОКИ (форматирование) ==========
print("\n13. F-СТРОКИ И ФОРМАТИРОВАНИЕ")
print(rasdelitel)

name = "Иван"
age = 25
pi = 3.14159265359

# Базовое использование
print(f"Меня зовут {name}, мне {age} лет")

# Форматирование чисел
print(f"Pi с 2 знаками: {pi:.2f}")
print(f"Pi с 5 знаками: {pi:.5f}")

# Выравнивание
print(f"Право: '{name:>10}'")
print(f"Лево: '{name:<10}'")
print(f"Центр: '{name:^10}'")

# Заполнение
print(f"С нулями: {age:05d}")
print(f"Со звёздами: {name:*^15}")

# Вычисления внутри f-строк
x, y = 10, 20
print(f"{x} + {y} = {x + y}")

# Вызов методов
text11 = "python"
print(f"Верхний регистр: {text11.upper()}")


print("\n" + rasdelitel)
print("[OK] ВСЕ МЕТОДЫ РАБОТЫ СО СТРОКАМИ ПРОДЕМОНСТРИРОВАНЫ!")
print(rasdelitel)
