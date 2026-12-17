"""
ЦИКЛ FOR В PYTHON - ПОЛНОЕ РУКОВОДСТВО

For - это цикл, который перебирает элементы итерируемого объекта (iterable).

СИНТАКСИС:
    for элемент in итерируемый_объект:
        # блок кода

ИТЕРИРУЕМЫЕ ОБЪЕКТЫ (iterable):
✓ Списки (list)
✓ Строки (str)
✓ Кортежи (tuple)
✓ Множества (set)
✓ Словари (dict)
✓ Файлы
✓ range()
✓ И любые объекты с методами __iter__() или __getitem__()

КОГДА ИСПОЛЬЗОВАТЬ:
✓ Известно количество итераций
✓ Нужно перебрать коллекцию
✓ Работа с последовательностями данных
✓ Обработка элементов списка/строки/словаря
✓ Когда нужен индекс элемента

КОГДА НЕ ИСПОЛЬЗОВАТЬ:
✗ Количество итераций заранее неизвестно → используйте while
✗ Нужна валидация ввода → while более подходит
✗ Условие выхода сложное и динамическое → while
"""

rasdelitel = "─" * 50
print(rasdelitel)
print("ЦИКЛ FOR - ПРИМЕРЫ И РЕКОМЕНДАЦИИ")
print(rasdelitel)


# ====================================================
# ПРИМЕР 1: БАЗОВЫЙ ПЕРЕБОР СПИСКА
# ====================================================
print("\n" + rasdelitel)
print("ПРИМЕР 1: БАЗОВЫЙ ПЕРЕБОР СПИСКА")
print(rasdelitel)
print("Самый простой и частый случай использования for")
print()

fruits = ["яблоко", "банан", "апельсин", "виноград"]

print("  Список:", fruits)
print("  Перебор элементов:")
for fruit in fruits:
    print(f"    - {fruit}")
# В Python: for fruit in fruits: (перебор элементов напрямую)
# В C, C++: for (int i = 0; i < len; i++) { fruit = fruits[i]; } (по индексу)
# В C#: foreach (var fruit in fruits) { } (аналогично Python)
# В Go: for _, fruit := range fruits { } (range возвращает индекс и значение)
# В JavaScript: for (let fruit of fruits) { } (for...of, аналогично Python)
# Python, C#, JavaScript имеют похожий синтаксис для перебора элементов

print("\n  ОБЪЯСНЕНИЕ:")
print("    for fruit in fruits:")
print("    • fruit - переменная, которая принимает значение каждого элемента")
print("    • fruits - итерируемый объект (список)")
print("    • На каждой итерации fruit = fruits[0], fruits[1], fruits[2]...")


# ====================================================
# ПРИМЕР 2: ИСПОЛЬЗОВАНИЕ range() ДЛЯ СЧЕТА
# ====================================================
print("\n" + rasdelitel)
print("ПРИМЕР 2: ИСПОЛЬЗОВАНИЕ range() ДЛЯ СЧЕТА")
print(rasdelitel)
print("✓ ИДЕАЛЬНО для случаев, когда нужно N итераций")
print()

print("  range(5) - числа от 0 до 4:")
for i in range(5):
    print(f"    Итерация {i}")

print("\n  range(2, 6) - числа от 2 до 5:")
for i in range(2, 6):
    print(f"    Число: {i}")

print("\n  range(0, 10, 2) - четные числа от 0 до 8 (шаг 2):")
for i in range(0, 10, 2):
    print(f"    Четное: {i}")

print("\n  range(10, 0, -1) - обратный отсчет от 10 до 1:")
for i in range(10, 0, -1):
    print(f"    {i}...")
print("    ПУСК!")

print("\n  ОБЪЯСНЕНИЕ range():")
print("    range(stop)           → 0, 1, 2, ..., stop-1")
print("    range(start, stop)    → start, start+1, ..., stop-1")
print("    range(start, stop, step) → start, start+step, ..., stop-1")


# ====================================================
# ПРИМЕР 3: ПЕРЕБОР СТРОКИ
# ====================================================
print("\n" + rasdelitel)
print("ПРИМЕР 3: ПЕРЕБОР СТРОКИ")
print(rasdelitel)
print("Строка - это последовательность символов")
print()

text = "Python"
print(f"  Строка: '{text}'")
print("  Перебор символов:")
for char in text:
    print(f"    '{char}'")

print("\n  Подсчет гласных букв:")
vowels = "аеёиоуыэюя"                # строка со всеми русскими гласными буквами
text_ru = "программирование"         # строка, которую будем анализировать
count = 0                            # переменная для подсчёта гласных, начинаем с нуля
for char in text_ru:                 # перебираем каждый символ в строке text_ru
    if char.lower() in vowels:       # если символ (в нижнем регистре) есть среди гласных
        count += 1                   # увеличиваем счётчик гласных на 1
        print(f"    Найдена гласная: '{char}'")  # выводим информацию о найденной гласной
print(f"  Всего гласных: {count}")   # выводим общее количество найденных гласных


# ====================================================
# ПРИМЕР 4: enumerate() - ПОЛУЧЕНИЕ ИНДЕКСА И ЗНАЧЕНИЯ
# ====================================================
print("\n" + rasdelitel)
print("ПРИМЕР 4: enumerate() - ИНДЕКС И ЗНАЧЕНИЕ")
print(rasdelitel)
print("✓ ОЧЕНЬ ПОЛЕЗНАЯ ФУНКЦИЯ!")
print("Когда нужно знать не только значение, но и его позицию")
print()

colors = ["красный", "зеленый", "синий", "желтый"]

print("  БЕЗ enumerate (нужно вручную считать):")
index = 0
for color in colors:
    print(f"    {index}: {color}")
    index += 1

print("\n  С enumerate (автоматически получаем индекс):")
for index, color in enumerate(colors):
    print(f"    {index}: {color}")

print("\n  enumerate с начальным индексом:")
for index, color in enumerate(colors, start=1):
    print(f"    Позиция {index}: {color}")

print("\n  ОБЪЯСНЕНИЕ:")
print("    enumerate(iterable) возвращает пары (индекс, элемент)")
print("    for index, value in enumerate(list):")
print("        # index - номер элемента (0, 1, 2, ...)")
print("        # value - сам элемент")


# ====================================================
# ПРИМЕР 5: ПЕРЕБОР СЛОВАРЯ
# ====================================================
print("\n" + rasdelitel)
print("ПРИМЕР 5: ПЕРЕБОР СЛОВАРЯ")
print(rasdelitel)
print("Словарь можно перебирать разными способами")
print()

student = {
    "имя": "Иван",
    "возраст": 20,
    "курс": 2,
    "средний_балл": 4.5
}

print("  Словарь:", student)
print()

print("  1. Перебор только ключей (по умолчанию):")
for key in student:
    print(f"    Ключ: {key}")

print("\n  2. Явное указание .keys():")
for key in student.keys():
    print(f"    Ключ: {key}")

print("\n  3. Перебор только значений:")
for value in student.values():
    print(f"    Значение: {value}")

print("\n  4. Перебор пар (ключ, значение) - САМЫЙ ПОЛЕЗНЫЙ:")
for key, value in student.items():
    print(f"    {key}: {value}")

print("\n  ОБЪЯСНЕНИЕ:")
print("    dict.keys()   → только ключи")
print("    dict.values() → только значения")
print("    dict.items()  → пары (ключ, значение) ← ИСПОЛЬЗУЙТЕ ЭТО!")


# ====================================================
# ПРИМЕР 6: ВЛОЖЕННЫЕ ЦИКЛЫ (NESTED LOOPS)
# ====================================================
print("\n" + rasdelitel)
print("ПРИМЕР 6: ВЛОЖЕННЫЕ ЦИКЛЫ")
print(rasdelitel)
print("Цикл внутри цикла - для работы с матрицами и таблицами")
print()

print("  Таблица умножения (часть):")
for i in range(1, 4):
    for j in range(1, 4):
        result = i * j
        print(f"    {i} × {j} = {result}", end="  ")
    print()  # Переход на новую строку

print("\n  Перебор вложенного списка:")
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print("  Матрица:")
for row in matrix:
    print(f"    {row}")

print("\n  Поэлементный перебор:")
for row_index, row in enumerate(matrix):
    for col_index, value in enumerate(row):
        print(f"    matrix[{row_index}][{col_index}] = {value}")

print("\n  ⚠️  ВНИМАНИЕ:")
print("    Вложенные циклы могут быть медленными!")
print("    Для больших данных рассмотрите использование NumPy")


# ====================================================
# ПРИМЕР 7: break - ДОСРОЧНЫЙ ВЫХОД ИЗ ЦИКЛА
# ====================================================
print("\n" + rasdelitel)
print("ПРИМЕР 7: break - ДОСРОЧНЫЙ ВЫХОД")
print(rasdelitel)
print("Прерывание цикла при выполнении условия")
print()

numbers = [1, 3, 5, 7, 9, 11, 13, 15]
target = 7

print(f"  Список: {numbers}")
print(f"  Ищем число {target}:")
print()

for num in numbers:
    print(f"    Проверяем: {num}")
    if num == target:
        print(f"    ✓ Найдено! {num}")
        break  # Выходим из цикла
else:
    # Блок else выполнится, если break не был вызван
    print(f"    ✗ Число {target} не найдено")

print("\n  ОБЪЯСНЕНИЕ:")
print("    break - немедленно прерывает цикл")
print("    После break выполнение продолжается после цикла")


# ====================================================
# ПРИМЕР 8: continue - ПРОПУСК ИТЕРАЦИИ
# ====================================================
print("\n" + rasdelitel)
print("ПРИМЕР 8: continue - ПРОПУСК ТЕКУЩЕЙ ИТЕРАЦИИ")
print(rasdelitel)
print("Пропускаем текущую итерацию и переходим к следующей")
print()

print("  Вывести только четные числа:")
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

for num in numbers:
    if num % 2 != 0:  # Если нечетное
        continue  # Пропускаем эту итерацию
    print(f"    {num} - четное")

print("\n  Альтернатива без continue (более читаемо):")
for num in numbers:
    if num % 2 == 0:  # Если четное
        print(f"    {num} - четное")

print("\n  ОБЪЯСНЕНИЕ:")
print("    continue - пропускает оставшийся код итерации")
print("    Переходит к следующему элементу цикла")


# ====================================================
# ПРИМЕР 9: else В ЦИКЛЕ for
# ====================================================
print("\n" + rasdelitel)
print("ПРИМЕР 9: ОПЕРАТОР else В ЦИКЛЕ for")
print(rasdelitel)
print("✓ УНИКАЛЬНАЯ ОСОБЕННОСТЬ PYTHON!")
print("else выполняется, если цикл завершился естественно (без break)")
print()

print("  ПРИМЕР 9.1: Цикл завершился естественно")
print("─" * 50)
numbers = [1, 2, 3, 4, 5]
target = 99  # Этого числа нет в списке

print(f"  Поиск {target} в {numbers}:")
for num in numbers:
    if num == target:
        print(f"    Найдено: {num}")
        break
else:
    # Выполнится, т.к. break не был вызван
    print(f"    ✗ Число {target} не найдено в списке")

print("\n  ПРИМЕР 9.2: Цикл прерван через break")
print("─" * 50)
target = 3  # Это число есть в списке

print(f"  Поиск {target} в {numbers}:")
for num in numbers:
    if num == target:
        print(f"    ✓ Найдено: {num}")
        break
else:
    # НЕ выполнится, т.к. был break
    print(f"    ✗ Число {target} не найдено")

print("\n  ОБЪЯСНЕНИЕ:")
print("    for ... else:")
print("    • else выполняется, если цикл завершился естественно")
print("    • else НЕ выполняется, если был break")
print("    • Полезно для проверки 'найдено/не найдено'")


# ====================================================
# ПРИМЕР 10: ПЕРЕБОР ФАЙЛА
# ====================================================
print("\n" + rasdelitel)
print("ПРИМЕР 10: ПЕРЕБОР ФАЙЛА ПОСТРОЧНО")
print(rasdelitel)
print("✓ ОЧЕНЬ УДОБНЫЙ СПОСОБ!")
print()

def read_file_example(filename):
    """Демонстрация чтения файла построчно"""
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            line_number = 0
            for line in file:
                line_number += 1
                print(f"    Строка {line_number}: {line.rstrip()}")
            print(f"\n  Всего строк: {line_number}")
    except FileNotFoundError:
        print(f"  ⚠️  Файл '{filename}' не найден")
    except Exception as e:
        print(f"  ❌ Ошибка: {e}")

# Демонстрация (закомментировано, т.к. файла может не быть):
# read_file_example("example.txt")

print("  Пример кода:")
print("    with open('file.txt', 'r') as file:")
print("        for line in file:")
print("            print(line.rstrip())")

print("\n  ПРЕИМУЩЕСТВА:")
print("    • Автоматически читает файл построчно")
print("    • Не нужно загружать весь файл в память")
print("    • Эффективно для больших файлов")


# ====================================================
# ПРИМЕР 11: zip() - ПАРАЛЛЕЛЬНЫЙ ПЕРЕБОР НЕСКОЛЬКИХ СПИСКОВ
# ====================================================
print("\n" + rasdelitel)
print("ПРИМЕР 11: zip() - ПАРАЛЛЕЛЬНЫЙ ПЕРЕБОР")
print(rasdelitel)
print("Перебор нескольких списков одновременно")
print()

names = ["Иван", "Мария", "Петр"]
ages = [20, 25, 30]
cities = ["Москва", "СПб", "Казань"]

print("  Списки:")
print(f"    Имена: {names}")
print(f"    Возрасты: {ages}")
print(f"    Города: {cities}")
print()

print("  Параллельный перебор:")
for name, age, city in zip(names, ages, cities):
    print(f"    {name}, {age} лет, г. {city}")

print("\n  С enumerate для получения индекса:")
for index, (name, age, city) in enumerate(zip(names, ages, cities)):
    print(f"    {index + 1}. {name}, {age} лет, г. {city}")

print("\n  ОБЪЯСНЕНИЕ:")
print("    zip(list1, list2, ...) объединяет элементы по позициям")
print("    Останавливается на самой короткой последовательности")


# ====================================================
# ПРИМЕР 12: ОБРАТНЫЙ ПЕРЕБОР (reversed)
# ====================================================
print("\n" + rasdelitel)
print("ПРИМЕР 12: ОБРАТНЫЙ ПЕРЕБОР")
print(rasdelitel)
print("Перебор элементов в обратном порядке")
print()

numbers = [1, 2, 3, 4, 5]

print("  Обычный порядок:")
for num in numbers:
    print(f"    {num}")

print("\n  Обратный порядок (reversed):")
for num in reversed(numbers):
    print(f"    {num}")

print("\n  Обратный порядок (слайсинг):")
for num in numbers[::-1]:
    print(f"    {num}")

print("\n  Обратный порядок с индексами:")
for i in range(len(numbers) - 1, -1, -1):
    print(f"    Индекс {i}: {numbers[i]}")

print("\n  РЕКОМЕНДАЦИЯ:")
print("    Используйте reversed() - он более читаемый и эффективный")


# ====================================================
# ПРИМЕР 13: ФИЛЬТРАЦИЯ И ПРЕОБРАЗОВАНИЕ В ЦИКЛЕ
# ====================================================
print("\n" + rasdelitel)
print("ПРИМЕР 13: ФИЛЬТРАЦИЯ И ПРЕОБРАЗОВАНИЕ")
print(rasdelitel)
print("Обработка элементов с условиями")
print()

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

print("  Исходный список:", numbers)
print()

print("  Квадраты четных чисел:")
squares = []
for num in numbers:
    if num % 2 == 0:
        squares.append(num ** 2)
        print(f"    {num}² = {num ** 2}")

print(f"\n  Результат: {squares}")

print("\n  Альтернатива (list comprehension - более питонично):")
squares_alt = [num ** 2 for num in numbers if num % 2 == 0]
print(f"    {squares_alt}")

print("\n  ОБЪЯСНЕНИЕ:")
print("    Можно комбинировать условия и преобразования")
print("    Но для простых случаев лучше использовать list comprehension")


# ====================================================
# ПРИМЕР 14: ПЕРЕБОР МНОЖЕСТВА (set)
# ====================================================
print("\n" + rasdelitel)
print("ПРИМЕР 14: ПЕРЕБОР МНОЖЕСТВА")
print(rasdelitel)
print("Множество - неупорядоченная коллекция уникальных элементов")
print()

unique_numbers = {3, 1, 4, 1, 5, 9, 2, 6, 5}

print(f"  Множество: {unique_numbers}")
print("  ⚠️  Порядок элементов может быть любым!")
print()

print("  Перебор элементов:")
for num in unique_numbers:
    print(f"    {num}")

print("\n  Сортированный перебор:")
for num in sorted(unique_numbers):
    print(f"    {num}")

print("\n  ОБЪЯСНЕНИЕ:")
print("    set не сохраняет порядок элементов")
print("    Используйте sorted() если нужен порядок")


# ====================================================
# ПРИМЕР 15: ПЕРЕБОР КОРТЕЖА (tuple)
# ====================================================
print("\n" + rasdelitel)
print("ПРИМЕР 15: ПЕРЕБОР КОРТЕЖА")
print(rasdelitel)
print("Кортеж перебирается так же, как список")
print()

coordinates = (10, 20), (30, 40), (50, 60)

print("  Координаты (кортеж кортежей):", coordinates)
print()

print("  Перебор координат:")
for x, y in coordinates:
    print(f"    Точка: ({x}, {y})")

print("\n  С индексом:")
for index, (x, y) in enumerate(coordinates):
    print(f"    Точка {index + 1}: x={x}, y={y}")


# ====================================================
# СРАВНЕНИЕ: FOR vs WHILE
# ====================================================
print("\n" + rasdelitel)
print("СРАВНЕНИЕ: FOR vs WHILE")
print(rasdelitel)

print("\n✓ ИСПОЛЬЗУЙТЕ FOR, когда:")
print("  • Известно количество итераций")
print("  • Нужно перебрать коллекцию (список, строка, словарь)")
print("  • Работаете с последовательностями")
print("  • Код более читаемый и безопасный")
print()
print("  Примеры:")
print("    for item in list:")
print("    for i in range(10):")
print("    for key, value in dict.items():")

print("\n✓ ИСПОЛЬЗУЙТЕ WHILE, когда:")
print("  • Количество итераций заранее неизвестно")
print("  • Условие выхода сложное или динамическое")
print("  • Нужна валидация ввода пользователя")
print("  • Работаете с потоками данных (файлы, сеть)")
print()
print("  Примеры:")
print("    while user_input != 'выход':")
print("    while not valid:")
print("    while True:  # с break внутри")


# ====================================================
# ⚠️ ЧАСТЫЕ ОШИБКИ И КАК ИХ ИЗБЕЖАТЬ
# ====================================================
print("\n" + rasdelitel)
print("⚠️  ЧАСТЫЕ ОШИБКИ")
print(rasdelitel)

print("\n❌ ОШИБКА 1: ИЗМЕНЕНИЕ СПИСКА ВО ВРЕМЯ ИТЕРАЦИИ")
print("─" * 50)
print("  ОПАСНО:")
print("    numbers = [1, 2, 3, 4, 5]")
print("    for num in numbers:")
print("        if num % 2 == 0:")
print("            numbers.remove(num)  # Может пропустить элементы!")
print()
print("  ПРАВИЛЬНО (создать новый список):")
print("    numbers = [num for num in numbers if num % 2 != 0]")
print()
print("  ИЛИ (перебор копии):")
print("    for num in numbers[:]:  # [:] создает копию")
print("        if num % 2 == 0:")
print("            numbers.remove(num)")

print("\n❌ ОШИБКА 2: ИСПОЛЬЗОВАНИЕ ИНДЕКСА ВМЕСТО enumerate()")
print("─" * 50)
print("  НЕУДОБНО:")
print("    for i in range(len(items)):")
print("        print(f'{i}: {items[i]}')")
print()
print("  ЛУЧШЕ:")
print("    for i, item in enumerate(items):")
print("        print(f'{i}: {item}')")

print("\n❌ ОШИБКА 3: НЕПРАВИЛЬНОЕ ИСПОЛЬЗОВАНИЕ else")
print("─" * 50)
print("  ЗАБЛУЖДЕНИЕ:")
print("    for item in items:")
print("        if item == target:")
print("            break")
print("    else:")
print("        print('Не найдено')")
print()
print("  Многие думают, что else = 'если не было break'")
print("  Но это правильно! else выполняется, если НЕ было break")

print("\n❌ ОШИБКА 4: ПЕРЕБОР СЛОВАРЯ БЕЗ .items()")
print("─" * 50)
print("  НЕУДОБНО:")
print("    for key in dict:")
print("        value = dict[key]")
print("        print(f'{key}: {value}')")
print()
print("  ЛУЧШЕ:")
print("    for key, value in dict.items():")
print("        print(f'{key}: {value}')")


# ====================================================
# ПРОДВИНУТЫЕ ПРИМЕРЫ
# ====================================================
print("\n" + rasdelitel)
print("ПРОДВИНУТЫЕ ПРИМЕРЫ")
print(rasdelitel)

print("\n" + "─" * 50)
print("ПРИМЕР 16: ГЕНЕРАТОРЫ И for")
print("─" * 50)
print("Генераторы - эффективный способ создания последовательностей")
print()

def squares_generator(n):
    """Генератор квадратов чисел"""
    for i in range(n):
        yield i ** 2

print("  Генератор квадратов от 0 до 4:")
for square in squares_generator(5):
    print(f"    {square}")

print("\n  Встроенные генераторы:")
print("    range(10)        - генератор чисел")
print("    enumerate(list) - генератор пар (индекс, элемент)")
print("    zip(list1, list2) - генератор кортежей")

print("\n" + "─" * 50)
print("ПРИМЕР 17: МНОЖЕСТВЕННОЕ ПРИСВАИВАНИЕ")
print("─" * 50)
print("Распаковка кортежей и списков в цикле")
print()

pairs = [(1, 'a'), (2, 'b'), (3, 'c')]

print("  Распаковка кортежей:")
for number, letter in pairs:
    print(f"    {number} → {letter}")

print("\n  Распаковка вложенных структур:")
matrix = [
    [(1, 2), (3, 4)],
    [(5, 6), (7, 8)]
]

for row in matrix:
    for x, y in row:
        print(f"    Координата: ({x}, {y})")


# ====================================================
# ТАБЛИЦА РЕКОМЕНДАЦИЙ
# ====================================================
print("\n" + rasdelitel)
print("ТАБЛИЦА: КОГДА ИСПОЛЬЗОВАТЬ FOR")
print(rasdelitel)

table_data = [
    ("Перебор списка", "for item in list:", "for fruit in fruits:"),
    ("Счет от 0 до N", "for i in range(N):", "for i in range(10):"),
    ("С индексом", "for i, item in enumerate(list):", "for i, x in enumerate(items):"),
    ("Словарь (ключ, значение)", "for k, v in dict.items():", "for name, age in people.items():"),
    ("Параллельный перебор", "for a, b in zip(list1, list2):", "for name, age in zip(names, ages):"),
    ("Обратный порядок", "for item in reversed(list):", "for num in reversed(numbers):"),
    ("Чтение файла", "for line in file:", "for line in open('file.txt'):"),
    ("Перебор строки", "for char in string:", "for char in 'Python':"),
]

print("\n{:<30} {:<35} {:<40}".format("СИТУАЦИЯ", "ПАТТЕРН", "ПРИМЕР"))
print("─" * 50)
for situation, pattern, example in table_data:
    print("{:<30} {:<35} {:<40}".format(situation, pattern, example))


# ====================================================
# BEST PRACTICES (ЛУЧШИЕ ПРАКТИКИ)
# ====================================================
print("\n" + rasdelitel)
print("BEST PRACTICES - ЛУЧШИЕ ПРАКТИКИ")
print(rasdelitel)

print("\n✓ ИСПОЛЬЗУЙТЕ ИМЕНА ПЕРЕМЕННЫХ В ЕДИНСТВЕННОМ ЧИСЛЕ:")
print("  ✓ for fruit in fruits:")
print("  ✓ for user in users:")
print("  ✗ for fruits in fruits:  # Неправильно!")

print("\n✓ ИСПОЛЬЗУЙТЕ enumerate() ВМЕСТО range(len()):")
print("  ✓ for i, item in enumerate(items):")
print("  ✗ for i in range(len(items)):")

print("\n✓ ИСПОЛЬЗУЙТЕ .items() ДЛЯ СЛОВАРЕЙ:")
print("  ✓ for key, value in dict.items():")
print("  ✗ for key in dict: value = dict[key]")

print("\n✓ ИСПОЛЬЗУЙТЕ list comprehension ДЛЯ ПРОСТЫХ ПРЕОБРАЗОВАНИЙ:")
print("  ✓ squares = [x**2 for x in numbers]")
print("  ✗ squares = []")
print("     for x in numbers:")
print("         squares.append(x**2)")

print("\n✓ ИЗБЕГАЙТЕ ИЗМЕНЕНИЯ СПИСКА ВО ВРЕМЯ ИТЕРАЦИИ:")
print("  ✓ new_list = [x for x in old_list if condition]")
print("  ✗ for x in old_list:")
print("       if condition:")
print("           old_list.remove(x)")

print("\n✓ ИСПОЛЬЗУЙТЕ break ДЛЯ ДОСРОЧНОГО ВЫХОДА:")
print("  ✓ for item in items:")
print("       if found:")
print("           break")
print("  ✗ found = False")
print("     for item in items:")
print("         if condition:")
print("             found = True")


print("\n" + rasdelitel)
print("КОНЕЦ РУКОВОДСТВА ПО ЦИКЛУ FOR")
print(rasdelitel)
