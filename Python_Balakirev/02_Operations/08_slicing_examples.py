"""
РАБОТА СО СЛАЙСАМИ (СРЕЗАМИ) В PYTHON

Слайсы (срезы) позволяют извлекать части последовательностей:
- списков (list)
- строк (str)
- кортежей (tuple)
- и других последовательностей

СИНТАКСИС: последовательность[start:stop:step]
    start — начальный индекс (включительно)
    stop — конечный индекс (НЕ включительно)
    step — шаг (по умолчанию 1)

Все параметры необязательны!
"""

rasdelitel = "─" * 70

# ============================================================================
# ЧАСТЬ 1: ОСНОВЫ СЛАЙСОВ
# ============================================================================

print(rasdelitel)
print("ЧАСТЬ 1: ОСНОВНЫЕ ОПЕРАЦИИ СО СЛАЙСАМИ")
print(rasdelitel)

# Создаем список для демонстрации
numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
print(f"Исходный список: {numbers}")
print()

# --- Простые срезы ---

# [start:stop] - от start до stop (не включая stop)
slice1 = numbers[2:7]
print(f"numbers[2:7] = {slice1}")
print("  => Элементы с индекса 2 до 7 (не включая 7)")
print("  => Результат: [2, 3, 4, 5, 6]")
# В Python: numbers[2:7] - элегантный синтаксис срезов
# В C, C++: нужна функция или цикл для копирования элементов
# В C#: numbers.Skip(2).Take(5).ToArray() (LINQ) или Array.Copy()
# В Go: numbers[2:7] (синтаксис срезов как в Python!)
# В JavaScript: numbers.slice(2, 7) (метод slice)
# Python и Go имеют самый удобный синтаксис для срезов
print()

# [:stop] - от начала до stop
slice2 = numbers[:5]
print(f"numbers[:5] = {slice2}")
print("  => Первые 5 элементов (индексы 0-4)")
print("  => Результат: [0, 1, 2, 3, 4]")
print()

# [start:] - от start до конца
slice3 = numbers[7:]
print(f"numbers[7:] = {slice3}")
print("  => Все элементы начиная с индекса 7")
print("  => Результат: [7, 8, 9]")
print()

# [:] - полная копия
slice4 = numbers[:]
print(f"numbers[:] = {slice4}")
print("  => Копия всего списка")
print("  => Создается НОВЫЙ список с теми же элементами")
# В Python: numbers[:] - простой способ создать копию списка
# В C, C++: нужна функция memcpy() или цикл для копирования массива
# В C#: numbers.ToArray() или numbers.Clone() или Array.Copy()
# В Go: make([]int, len(numbers)); copy(newSlice, numbers)
# В JavaScript: [...numbers] или numbers.slice() (spread или slice)
# Python синтаксис самый простой для копирования
print()

# ============================================================================
# ЧАСТЬ 2: ОТРИЦАТЕЛЬНЫЕ ИНДЕКСЫ
# ============================================================================

print(rasdelitel)
print("ЧАСТЬ 2: ОТРИЦАТЕЛЬНЫЕ ИНДЕКСЫ В СЛАЙСАХ")
print(rasdelitel)

print(f"Исходный список: {numbers}")
print()

# Отрицательные индексы считают с конца списка
# -1 = последний элемент, -2 = предпоследний и т.д.

# Последние 3 элемента
slice5 = numbers[-3:]
print(f"numbers[-3:] = {slice5}")
print("  => Последние 3 элемента")
# В Python: numbers[-3:] - отрицательные индексы для отсчёта с конца
# В C, C++: numbers[len-3:len] (нужно вычислять длину)
# В C#: numbers.Skip(numbers.Length - 3).ToArray() (LINQ)
# В Go: numbers[len(numbers)-3:] (нужно вычислять длину)
# В JavaScript: numbers.slice(-3) (отрицательные индексы поддерживаются)
# Python и JavaScript поддерживают отрицательные индексы в срезах
print("  => -3 означает 'третий с конца'")
print()

# Все элементы кроме последних двух
slice6 = numbers[:-2]
print(f"numbers[:-2] = {slice6}")
print("  => Все элементы кроме последних двух")
print("  => Останавливается на индексе -2 (не включая его)")
print()

# От третьего элемента до предпоследнего
slice7 = numbers[2:-1]
print(f"numbers[2:-1] = {slice7}")
print("  => С индекса 2 до последнего (не включая последний)")
print("  => Результат: [2, 3, 4, 5, 6, 7, 8]")
print()

# Комбинация отрицательных индексов
slice8 = numbers[-7:-2]
print(f"numbers[-7:-2] = {slice8}")
print("  => С 7-го элемента с конца до 2-го с конца")
print("  => Результат: [3, 4, 5, 6, 7]")
print()

# ============================================================================
# ЧАСТЬ 3: ИСПОЛЬЗОВАНИЕ ШАГА (STEP)
# ============================================================================

print(rasdelitel)
print("ЧАСТЬ 3: ПАРАМЕТР ШАГА (STEP)")
print(rasdelitel)

print(f"Исходный список: {numbers}")
print()

# [start:stop:step] - каждый step-й элемент

# Каждый второй элемент
slice9 = numbers[::2]
print(f"numbers[::2] = {slice9}")
print("  => Каждый второй элемент (шаг = 2)")
print("  => Берем элементы с индексами: 0, 2, 4, 6, 8")
print()

# Каждый третий элемент
slice10 = numbers[::3]
print(f"numbers[::3] = {slice10}")
print("  => Каждый третий элемент (шаг = 3)")
print("  => Результат: [0, 3, 6, 9]")
print()

# Каждый второй элемент с 1 до 8
slice11 = numbers[1:8:2]
print(f"numbers[1:8:2] = {slice11}")
print("  => С индекса 1 до 8 с шагом 2")
print("  => Берем элементы с индексами: 1, 3, 5, 7")
print()

# Отрицательный шаг - обход в обратном порядке
slice12 = numbers[::-1]
print(f"numbers[::-1] = {slice12}")
print("  => Разворот списка (шаг = -1)")
print("  => Идем с конца к началу")
print()

# Каждый второй элемент в обратном порядке
slice13 = numbers[::-2]
print(f"numbers[::-2] = {slice13}")
print("  => Каждый второй элемент в обратном порядке")
print("  => Результат: [9, 7, 5, 3, 1]")
print()

# Обратный порядок с границами
slice14 = numbers[7:2:-1]
print(f"numbers[7:2:-1] = {slice14}")
print("  => С индекса 7 до 2 (не включая) в обратном порядке")
print("  => Результат: [7, 6, 5, 4, 3]")
print()

# ============================================================================
# ЧАСТЬ 4: СЛАЙСЫ СО СТРОКАМИ
# ============================================================================

print(rasdelitel)
print("ЧАСТЬ 4: СЛАЙСЫ СО СТРОКАМИ")
print(rasdelitel)

text = "Python Programming"
print(f"Исходная строка: '{text}'")
print()

# Извлечение подстроки
substring1 = text[0:6]
print(f"text[0:6] = '{substring1}'")
print("  => Первые 6 символов: 'Python'")
print()

# Последнее слово
substring2 = text[7:]
print(f"text[7:] = '{substring2}'")
print("  => Все символы начиная с индекса 7: 'Programming'")
print()

# Каждый второй символ
substring3 = text[::2]
print(f"text[::2] = '{substring3}'")
print("  => Каждый второй символ")
print()

# Переворот строки
substring4 = text[::-1]
print(f"text[::-1] = '{substring4}'")
print("  => Строка в обратном порядке: 'gnimmargorP nohtyP'")
print()

# Проверка на палиндром (одинаково читается в обе стороны)
word1 = "radar"
word2 = "python"
print(f"Проверка палиндрома для '{word1}': {word1 == word1[::-1]}")
print(f"Проверка палиндрома для '{word2}': {word2 == word2[::-1]}")
print()

# ============================================================================
# ЧАСТЬ 5: ИЗМЕНЕНИЕ СПИСКОВ С ПОМОЩЬЮ СЛАЙСОВ
# ============================================================================

print(rasdelitel)
print("ЧАСТЬ 5: ИЗМЕНЕНИЕ СПИСКОВ ЧЕРЕЗ СЛАЙСЫ")
print(rasdelitel)

# Слайсы можно использовать не только для чтения, но и для записи!

# Создаем копию для экспериментов
nums = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
print(f"Исходный список: {nums}")
print()

# --- Замена части списка ---

# Замена элементов с 2 по 5
nums_copy = nums.copy()
nums_copy[2:5] = [20, 30, 40]
print(f"nums[2:5] = [20, 30, 40]")
print(f"Результат: {nums_copy}")
print("  => Заменили элементы [2, 3, 4] на [20, 30, 40]")
print()

# Замена на разное количество элементов
nums_copy = nums.copy()
nums_copy[2:5] = [100, 200]
print(f"nums[2:5] = [100, 200]")
print(f"Результат: {nums_copy}")
print("  => Заменили 3 элемента на 2 элемента")
print("  => Список стал короче!")
print()

# Вставка элементов (пустой срез)
nums_copy = nums.copy()
nums_copy[3:3] = [99, 88, 77]
print(f"nums[3:3] = [99, 88, 77]")
print(f"Результат: {nums_copy}")
print("  => Вставка элементов на позицию 3")
print("  => Пустой срез [3:3] означает 'между индексами 2 и 3'")
print()

# Удаление элементов
nums_copy = nums.copy()
nums_copy[2:6] = []
print(f"nums[2:6] = []")
print(f"Результат: {nums_copy}")
print("  => Удалили элементы с индекса 2 по 5 включительно")
print()

# Замена с шагом (длина должна совпадать!)
nums_copy = nums.copy()
nums_copy[::2] = [10, 30, 50, 70, 90]
print(f"nums[::2] = [10, 30, 50, 70, 90]")
print(f"Результат: {nums_copy}")
print("  => Заменили каждый второй элемент")
print("  => Количество элементов должно совпадать!")
print()

# Очистка списка через слайс
nums_copy = nums.copy()
nums_copy[:] = []
print(f"nums[:] = []")
print(f"Результат: {nums_copy}")
print("  => Полная очистка списка (эквивалент clear())")
print()

# ============================================================================
# ЧАСТЬ 6: ПРАКТИЧЕСКИЕ ПРИМЕРЫ
# ============================================================================

print(rasdelitel)
print("ЧАСТЬ 6: ПРАКТИЧЕСКИЕ ПРИМЕРЫ")
print(rasdelitel)
print()

# --- Пример 1: Разделение списка на части ---
print("ПРИМЕР 1: Разделение списка на три части")
data = list(range(20))
print(f"Данные: {data}")

third = len(data) // 3
part1 = data[:third]
part2 = data[third:2*third]
part3 = data[2*third:]

print(f"Первая треть:  {part1}")
print(f"Вторая треть:  {part2}")
print(f"Третья треть:  {part3}")
print()

# --- Пример 2: Извлечение четных и нечетных элементов ---
print("ПРИМЕР 2: Четные и нечетные позиции")
letters = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H']
print(f"Буквы: {letters}")

even_positions = letters[::2]   # Индексы: 0, 2, 4, 6
odd_positions = letters[1::2]   # Индексы: 1, 3, 5, 7

print(f"Четные позиции (0, 2, 4...): {even_positions}")
print(f"Нечетные позиции (1, 3, 5...): {odd_positions}")
print()

# --- Пример 3: Получение первых и последних N элементов ---
print("ПРИМЕР 3: Первые и последние N элементов")
scores = [85, 92, 78, 95, 88, 76, 90, 94, 89, 87]
print(f"Оценки: {scores}")

n = 3
top_n = sorted(scores, reverse=True)[:n]
bottom_n = sorted(scores)[:n]

print(f"Топ-{n} оценок: {top_n}")
print(f"Худшие {n} оценки: {bottom_n}")
print()

# --- Пример 4: Работа с матрицей (список списков) ---
print("ПРИМЕР 4: Срезы в двумерных списках")
matrix = [
    [1, 2, 3, 4],
    [5, 6, 7, 8],
    [9, 10, 11, 12]
]

print("Исходная матрица:")
for row in matrix:
    print(row)
print()

# Извлечение строк
first_row = matrix[0]
last_row = matrix[-1]
print(f"Первая строка: {first_row}")
print(f"Последняя строка: {last_row}")
print()

# Извлечение столбца (нужен цикл или list comprehension)
first_column = [row[0] for row in matrix]
print(f"Первый столбец: {first_column}")
print()

# Подматрица (первые 2 строки, первые 3 столбца)
submatrix = [row[:3] for row in matrix[:2]]
print("Подматрица (2x3):")
for row in submatrix:
    print(row)
print()

# --- Пример 5: Удаление дубликатов с сохранением порядка ---
print("ПРИМЕР 5: Обработка последовательностей")
sequence = [1, 2, 2, 3, 3, 3, 4, 4, 5]
print(f"Последовательность: {sequence}")

# Находим индексы начала каждой группы одинаковых элементов
unique_indices = [0]  # Первый элемент всегда уникален
for i in range(1, len(sequence)):
    if sequence[i] != sequence[i-1]:
        unique_indices.append(i)

unique_values = [sequence[i] for i in unique_indices]
print(f"Уникальные значения: {unique_values}")
print()

# --- Пример 6: Циклический сдвиг элементов ---
print("ПРИМЕР 6: Циклический сдвиг")
original = [1, 2, 3, 4, 5]
print(f"Исходный список: {original}")

# Сдвиг влево на 2 позиции
shift_left = original[2:] + original[:2]
print(f"Сдвиг влево на 2: {shift_left}")

# Сдвиг вправо на 2 позиции (то же что влево на len-2)
shift_right = original[-2:] + original[:-2]
print(f"Сдвиг вправо на 2: {shift_right}")
print()

# --- Пример 7: Форматирование номера телефона ---
print("ПРИМЕР 7: Обработка строк с помощью слайсов")
phone = "79991234567"
print(f"Номер телефона: {phone}")

# Форматирование: +7 (999) 123-45-67
formatted = f"+{phone[0]} ({phone[1:4]}) {phone[4:7]}-{phone[7:9]}-{phone[9:]}"
print(f"Отформатированный: {formatted}")
print()

# --- Пример 8: Проверка префикса/суффикса ---
print("ПРИМЕР 8: Проверка начала и конца")
filename = "document.pdf"
print(f"Имя файла: {filename}")

# Проверка расширения
extension = filename[-4:]
print(f"Расширение: {extension}")
print(f"Это PDF? {extension == '.pdf'}")

# Альтернатива: встроенные методы
print(f"Используя startswith(): {filename.startswith('doc')}")
print(f"Используя endswith(): {filename.endswith('.pdf')}")
print()

# ============================================================================
# ЧАСТЬ 7: ОБЪЕКТ SLICE
# ============================================================================

print(rasdelitel)
print("ЧАСТЬ 7: ОБЪЕКТ SLICE (ИМЕНОВАННЫЕ СРЕЗЫ)")
print(rasdelitel)
print()

# Можно создавать объекты slice для повторного использования
print("Создание именованных срезов для читаемости кода:")
print()

# Пример: парсинг строки фиксированной длины
record = "John      Doe       30  Engineer    "
print(f"Запись: '{record}'")
print()

# Определяем срезы для полей
FIRST_NAME = slice(0, 10)
LAST_NAME = slice(10, 20)
AGE = slice(20, 24)
POSITION = slice(24, 36)

# Используем именованные срезы
first_name = record[FIRST_NAME].strip()
last_name = record[LAST_NAME].strip()
age = record[AGE].strip()
position = record[POSITION].strip()

print(f"Имя: {first_name}")
print(f"Фамилия: {last_name}")
print(f"Возраст: {age}")
print(f"Должность: {position}")
print()

# Атрибуты объекта slice
print(f"Атрибуты FIRST_NAME slice:")
print(f"  start: {FIRST_NAME.start}")
print(f"  stop: {FIRST_NAME.stop}")
print(f"  step: {FIRST_NAME.step}")
print()

# ============================================================================
# ЧАСТЬ 8: ОСОБЫЕ СЛУЧАИ И ОШИБКИ
# ============================================================================

print(rasdelitel)
print("ЧАСТЬ 8: ГРАНИЧНЫЕ СЛУЧАИ И ВАЖНЫЕ ОСОБЕННОСТИ")
print(rasdelitel)
print()

test_list = [0, 1, 2, 3, 4]
print(f"Тестовый список: {test_list}")
print()

# Выход за границы в слайсах НЕ вызывает ошибку
print("1. Индексы за пределами списка:")
result = test_list[2:100]
print(f"   test_list[2:100] = {result}")
print("   => Просто берет элементы до конца списка")
print()

result = test_list[-100:3]
print(f"   test_list[-100:3] = {result}")
print("   => Начинает с начала списка")
print()

# Пустые срезы
print("2. Пустые срезы:")
result = test_list[3:3]
print(f"   test_list[3:3] = {result}")
print("   => Пустой список (start == stop)")
print()

result = test_list[5:3]
print(f"   test_list[5:3] = {result}")
print("   => Пустой список (start > stop при положительном шаге)")
print()

# Нулевой шаг вызывает ошибку
print("3. Недопустимый шаг:")
try:
    result = test_list[::0]
except ValueError as e:
    print(f"   test_list[::0] => ValueError: {e}")
    print("   => Шаг не может быть равен нулю!")
print()

# Копирование vs присваивание
print("4. Важная разница: копирование vs присваивание")
original = [1, 2, 3, 4, 5]
print(f"   Оригинал: {original}")

# Создание копии через слайс
copy_slice = original[:]
copy_slice[0] = 999
print(f"   После изменения копии (слайс):")
print(f"     Оригинал: {original}")
print(f"     Копия: {copy_slice}")
print("   => Оригинал не изменился!")
print()

# Простое присваивание (ссылка)
reference = original
reference[0] = 777
print(f"   После изменения ссылки:")
print(f"     Оригинал: {original}")
print(f"     Ссылка: {reference}")
print("   => Оригинал изменился! Это одни и те же данные")
print()

# ============================================================================
# ЧАСТЬ 9: ПРОИЗВОДИТЕЛЬНОСТЬ И ОПТИМИЗАЦИЯ
# ============================================================================

print(rasdelitel)
print("ЧАСТЬ 9: СОВЕТЫ ПО ПРОИЗВОДИТЕЛЬНОСТИ")
print(rasdelitel)
print()

print("1. Слайсы создают КОПИЮ данных:")
print("   numbers[:] создает новый список")
print("   Для больших данных это может быть затратно")
print()

print("2. Для итерации лучше использовать range:")
print("   [X] Медленно: for item in big_list[1000:2000]")
print("   [V] Быстрее: for i in range(1000, 2000): item = big_list[i]")
print()

print("3. Изменение через слайс эффективнее цикла:")
print("   [V] numbers[:5] = [0] * 5")
print("   [X] for i in range(5): numbers[i] = 0")
print()

print("4. Для проверки префикса/суффикса используйте методы:")
print("   [V] text.startswith('prefix')")
print("   [X] text[:6] == 'prefix'")
print()

# ============================================================================
# ИТОГОВАЯ ШПАРГАЛКА
# ============================================================================

print(rasdelitel)
print("ШПАРГАЛКА ПО СЛАЙСАМ")
print(rasdelitel)
print()

cheatsheet = """
БАЗОВЫЙ СИНТАКСИС:
  [start:stop:step]

ЧАСТО ИСПОЛЬЗУЕМЫЕ ПАТТЕРНЫ:
  a[:]           # полная копия
  a[start:]      # с start до конца
  a[:stop]       # от начала до stop
  a[start:stop]  # от start до stop
  
  a[-1]          # последний элемент
  a[-2:]         # последние 2 элемента
  a[:-1]         # все кроме последнего
  
  a[::2]         # каждый второй
  a[1::2]        # каждый второй, начиная с индекса 1
  a[::-1]        # разворот
  a[::-2]        # каждый второй в обратном порядке
  
  a[start:stop:step]  # комбинация всех параметров

ОСОБЕННОСТИ:
  - Индексы за границами НЕ вызывают ошибку
  - step = 0 вызывает ValueError
  - Отрицательный step меняет направление
  - Слайсы создают копию данных
  - Можно присваивать слайсам (только для изменяемых типов)

ПРИМЕНЕНИЕ:
  - Списки: можно читать и изменять
  - Строки: только чтение (строки неизменяемы)
  - Кортежи: только чтение (кортежи неизменяемы)
"""

print(cheatsheet)

print(rasdelitel)
print("КОНЕЦ ПРИМЕРОВ")
print(rasdelitel)
