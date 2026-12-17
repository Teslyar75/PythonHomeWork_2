"""
ВЛОЖЕННЫЕ СПИСКИ (NESTED LISTS) В PYTHON

Вложенные списки - это списки, которые содержат другие списки в качестве элементов.
Они используются для представления многомерных данных: матриц, таблиц, игровых полей,
иерархических структур и многого другого.

ОСНОВНЫЕ ТЕМЫ:
1. Создание вложенных списков
2. Доступ к элементам
3. Изменение элементов
4. Итерация по вложенным спискам
5. Операции с матрицами
6. List comprehensions
7. Копирование вложенных списков
8. Практические примеры
"""

rasdelitel = "─" * 70

# ============================================================================
# ЧАСТЬ 1: СОЗДАНИЕ ВЛОЖЕННЫХ СПИСКОВ
# ============================================================================

print(rasdelitel)
print("ЧАСТЬ 1: СОЗДАНИЕ ВЛОЖЕННЫХ СПИСКОВ")
print(rasdelitel)
print()

# --- Способ 1: Явное создание ---

print("1. Явное создание вложенного списка")
print(rasdelitel)

# Простой вложенный список
simple_nested = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
print(f"Вложенный список: {simple_nested}")
print(f"Тип: {type(simple_nested)}")
print(f"Длина внешнего списка: {len(simple_nested)}")
print(f"Первый элемент (список): {simple_nested[0]}")
print()

# Список списков разной длины
irregular = [[1, 2], [3, 4, 5], [6]]
print(f"Неровный список: {irregular}")
print(f"Длины внутренних списков: {[len(row) for row in irregular]}")
print()

# Список с разными типами данных
mixed = [
    ['яблоко', 'банан', 'апельсин'],
    [10, 20, 30],
    [True, False, True]
]
print(f"Смешанный список:")
for i, row in enumerate(mixed):
    print(f"  Строка {i}: {row}")
print()

# --- Способ 2: Создание с помощью циклов ---

print("2. Создание с помощью циклов")
print(rasdelitel)

# Создание матрицы 3x3 заполненной нулями
rows, cols = 3, 3
matrix_zeros = []

for i in range(rows):
    row = []
    for j in range(cols):
        row.append(0)
    matrix_zeros.append(row)

print(f"Матрица {rows}x{cols} из нулей:")
for row in matrix_zeros:
    print(f"  {row}")
print()

# Создание матрицы с последовательными числами
counter = 1
matrix_seq = []

for i in range(3):
    row = []
    for j in range(4):
        row.append(counter)
        counter += 1
    matrix_seq.append(row)

print(f"Матрица 3x4 с последовательными числами:")
for row in matrix_seq:
    print(f"  {row}")
print()

# --- Способ 3: List comprehension (генератор списков) ---

print("3. Создание с помощью list comprehension")
print(rasdelitel)

# Матрица 4x5 из нулей
matrix_comp = [[0 for j in range(5)] for i in range(4)]
print(f"Матрица 4x5 (list comprehension):")
for row in matrix_comp:
    print(f"  {row}")
print()

# Матрица с номерами строк и столбцов
matrix_indices = [[i * 10 + j for j in range(4)] for i in range(3)]
print(f"Матрица с индексами:")
for row in matrix_indices:
    print(f"  {row}")
print()

# Единичная матрица (Identity matrix)
size = 4
identity = [[1 if i == j else 0 for j in range(size)] for i in range(size)]
print(f"Единичная матрица {size}x{size}:")
for row in identity:
    print(f"  {row}")
print()

# --- ВАЖНО: Ошибка при создании вложенных списков ---

print("ВАЖНО: Типичная ошибка при создании!")
print(rasdelitel)

# НЕПРАВИЛЬНО: создание ссылок на один и тот же список
wrong_matrix = [[0] * 3] * 3
print(f"Неправильное создание [[0] * 3] * 3:")
print(f"  {wrong_matrix}")

# Попытка изменить один элемент
wrong_matrix[0][0] = 9
print(f"После изменения wrong_matrix[0][0] = 9:")
print(f"  {wrong_matrix}")
print("  => Изменились ВСЕ строки! Это одна и та же строка!")
print()

# ПРАВИЛЬНО: создание независимых списков
right_matrix = [[0] * 3 for _ in range(3)]
print(f"Правильное создание [[0] * 3 for _ in range(3)]:")
print(f"  {right_matrix}")

right_matrix[0][0] = 9
print(f"После изменения right_matrix[0][0] = 9:")
print(f"  {right_matrix}")
print("  => Изменилась только первая строка!")
print()

# Проверка идентичности
wrong = [[0] * 3] * 3
right = [[0] * 3 for _ in range(3)]

print("Проверка идентичности строк:")
print(f"  wrong[0] is wrong[1]: {wrong[0] is wrong[1]} (одна и та же строка!)")
print(f"  right[0] is right[1]: {right[0] is right[1]} (разные строки)")
print()

# ============================================================================
# ЧАСТЬ 2: ДОСТУП К ЭЛЕМЕНТАМ ВЛОЖЕННЫХ СПИСКОВ
# ============================================================================

print(rasdelitel)
print("ЧАСТЬ 2: ДОСТУП К ЭЛЕМЕНТАМ")
print(rasdelitel)
print()

# Создаем тестовую матрицу
matrix = [
    [1, 2, 3, 4],
    [5, 6, 7, 8],
    [9, 10, 11, 12]
]

print("Тестовая матрица:")
for i, row in enumerate(matrix):
    print(f"  Строка {i}: {row}")
print()

# --- Доступ через двойную индексацию ---

print("1. Доступ к элементам через индексы")
print(rasdelitel)

# Получение строки
print(f"matrix[0] = {matrix[0]}")
print("  => Первая строка (это список)")
print()

# Получение элемента
print(f"matrix[1][2] = {matrix[1][2]}")
print("  => Элемент во второй строке, третьей позиции")
print()

# Разбивка на два шага
row = matrix[2]
element = row[1]
print(f"row = matrix[2] => {row}")
print(f"element = row[1] => {element}")
print("  => То же самое, что matrix[2][1]")
print()

# Отрицательные индексы
print("Отрицательные индексы:")
print(f"matrix[-1] = {matrix[-1]}")
print("  => Последняя строка")
print(f"matrix[-1][-1] = {matrix[-1][-1]}")
print("  => Последний элемент последней строки")
print(f"matrix[0][-2] = {matrix[0][-2]}")
print("  => Предпоследний элемент первой строки")
print()

# --- Срезы вложенных списков ---

print("2. Срезы (slicing) с вложенными списками")
print(rasdelitel)

# Срез внешнего списка (получаем подматрицу)
submatrix = matrix[0:2]
print(f"matrix[0:2] = {submatrix}")
print("  => Первые две строки")
print()

# Срез внутреннего списка
print(f"matrix[1][1:3] = {matrix[1][1:3]}")
print("  => Элементы [1:3] из второй строки")
print()

# Комбинация срезов
print("Получение столбца (требует list comprehension):")
column = [row[2] for row in matrix]
print(f"Столбец 2: {column}")
print()

# Извлечение подматрицы
print("Извлечение подматрицы 2x2:")
submatrix_2x2 = [row[1:3] for row in matrix[0:2]]
for row in submatrix_2x2:
    print(f"  {row}")
print()

# ============================================================================
# ЧАСТЬ 3: ИЗМЕНЕНИЕ ЭЛЕМЕНТОВ ВЛОЖЕННЫХ СПИСКОВ
# ============================================================================

print(rasdelitel)
print("ЧАСТЬ 3: ИЗМЕНЕНИЕ ЭЛЕМЕНТОВ")
print(rasdelitel)
print()

# Создаем копию для демонстрации
test_matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print("Исходная матрица:")
for row in test_matrix:
    print(f"  {row}")
print()

# --- Изменение отдельного элемента ---

print("1. Изменение отдельного элемента")
print(rasdelitel)

test_matrix[1][1] = 99
print(f"После test_matrix[1][1] = 99:")
for row in test_matrix:
    print(f"  {row}")
print()

# --- Изменение целой строки ---

print("2. Изменение целой строки")
print(rasdelitel)

test_matrix[0] = [10, 20, 30]
print(f"После test_matrix[0] = [10, 20, 30]:")
for row in test_matrix:
    print(f"  {row}")
print()

# --- Изменение нескольких элементов через срез ---

print("3. Изменение через срез")
print(rasdelitel)

test_matrix[2][0:2] = [100, 200]
print(f"После test_matrix[2][0:2] = [100, 200]:")
for row in test_matrix:
    print(f"  {row}")
print()

# --- Добавление строк и столбцов ---

print("4. Добавление строк")
print(rasdelitel)

# Добавление строки
test_matrix.append([11, 12, 13])
print(f"После append([11, 12, 13]):")
for row in test_matrix:
    print(f"  {row}")
print()

# Вставка строки
test_matrix.insert(1, [21, 22, 23])
print(f"После insert(1, [21, 22, 23]):")
for row in test_matrix:
    print(f"  {row}")
print()

# Добавление "столбца" (элемента в каждую строку)
print("Добавление элемента в каждую строку (имитация добавления столбца):")
for row in test_matrix:
    row.append(0)

for row in test_matrix:
    print(f"  {row}")
print()

# ============================================================================
# ЧАСТЬ 4: ИТЕРАЦИЯ ПО ВЛОЖЕННЫМ СПИСКАМ
# ============================================================================

print(rasdelitel)
print("ЧАСТЬ 4: ИТЕРАЦИЯ ПО ВЛОЖЕННЫМ СПИСКАМ")
print(rasdelitel)
print()

# Тестовая матрица
data = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

# --- Способ 1: Простой цикл for ---

print("1. Простой цикл for (по строкам)")
print(rasdelitel)

for row in data:
    print(f"Строка: {row}")
print()

# --- Способ 2: Вложенные циклы ---

print("2. Вложенные циклы (по каждому элементу)")
print(rasdelitel)

print("Все элементы:")
for row in data:
    for element in row:
        print(f"  {element}", end=' ')
print()
print()

# --- Способ 3: С индексами ---

print("3. Итерация с индексами")
print(rasdelitel)

for i in range(len(data)):
    for j in range(len(data[i])):
        print(f"data[{i}][{j}] = {data[i][j]}")
print()

# --- Способ 4: С enumerate ---

print("4. Использование enumerate()")
print(rasdelitel)

for i, row in enumerate(data):
    for j, element in enumerate(row):
        print(f"Позиция ({i}, {j}): {element}")
print()

# --- Итерация по столбцам ---

print("5. Итерация по столбцам")
print(rasdelitel)

# Предполагаем, что все строки одинаковой длины
if data:
    num_cols = len(data[0])
    for col_idx in range(num_cols):
        column = [row[col_idx] for row in data]
        print(f"Столбец {col_idx}: {column}")
print()

# --- Итерация по диагонали ---

print("6. Итерация по главной диагонали")
print(rasdelitel)

diagonal = [data[i][i] for i in range(min(len(data), len(data[0])))]
print(f"Главная диагональ: {diagonal}")
print()

# ============================================================================
# ЧАСТЬ 5: ОПЕРАЦИИ С МАТРИЦАМИ
# ============================================================================

print(rasdelitel)
print("ЧАСТЬ 5: ОПЕРАЦИИ С МАТРИЦАМИ")
print(rasdelitel)
print()

# --- Сложение матриц ---

print("1. Сложение матриц")
print(rasdelitel)

matrix_a = [
    [1, 2, 3],
    [4, 5, 6]
]

matrix_b = [
    [10, 20, 30],
    [40, 50, 60]
]

print("Матрица A:")
for row in matrix_a:
    print(f"  {row}")

print("\nМатрица B:")
for row in matrix_b:
    print(f"  {row}")

# Сложение элемент за элементом
result = []
for i in range(len(matrix_a)):
    row = []
    for j in range(len(matrix_a[i])):
        row.append(matrix_a[i][j] + matrix_b[i][j])
    result.append(row)

print("\nA + B:")
for row in result:
    print(f"  {row}")
print()

# То же самое через list comprehension
result_comp = [[matrix_a[i][j] + matrix_b[i][j] 
                for j in range(len(matrix_a[i]))] 
               for i in range(len(matrix_a))]

print("A + B (через list comprehension):")
for row in result_comp:
    print(f"  {row}")
print()

# --- Умножение матрицы на скаляр ---

print("2. Умножение матрицы на число")
print(rasdelitel)

matrix = [[1, 2], [3, 4], [5, 6]]
scalar = 3

print("Исходная матрица:")
for row in matrix:
    print(f"  {row}")

print(f"\nУмножение на {scalar}:")
scaled = [[element * scalar for element in row] for row in matrix]
for row in scaled:
    print(f"  {row}")
print()

# --- Транспонирование матрицы ---

print("3. Транспонирование матрицы")
print(rasdelitel)

matrix = [
    [1, 2, 3, 4],
    [5, 6, 7, 8],
    [9, 10, 11, 12]
]

print("Исходная матрица 3x4:")
for row in matrix:
    print(f"  {row}")

# Транспонирование: строки становятся столбцами
transposed = [[matrix[i][j] for i in range(len(matrix))] 
              for j in range(len(matrix[0]))]

print("\nТранспонированная матрица 4x3:")
for row in transposed:
    print(f"  {row}")
print()

# Альтернатива с использованием zip (более элегантно)
transposed_zip = [list(col) for col in zip(*matrix)]
print("Транспонирование через zip(*matrix):")
for row in transposed_zip:
    print(f"  {row}")
print()

# --- Поиск максимума/минимума ---

print("4. Поиск максимума и минимума")
print(rasdelitel)

matrix = [
    [15, 23, 8],
    [42, 7, 31],
    [9, 50, 18]
]

print("Матрица:")
for row in matrix:
    print(f"  {row}")
print()

# Максимум в каждой строке
print("Максимум в каждой строке:")
for i, row in enumerate(matrix):
    print(f"  Строка {i}: {max(row)}")
print()

# Общий максимум
all_elements = [element for row in matrix for element in row]
print(f"Максимальный элемент матрицы: {max(all_elements)}")
print(f"Минимальный элемент матрицы: {min(all_elements)}")
print()

# Поиск позиции максимума
max_val = max(all_elements)
for i, row in enumerate(matrix):
    for j, element in enumerate(row):
        if element == max_val:
            print(f"Максимум {max_val} находится на позиции ({i}, {j})")
print()

# --- Сумма элементов ---

print("5. Суммы элементов")
print(rasdelitel)

# Сумма всех элементов
total = sum(sum(row) for row in matrix)
print(f"Сумма всех элементов: {total}")
print()

# Сумма каждой строки
print("Сумма каждой строки:")
for i, row in enumerate(matrix):
    print(f"  Строка {i}: {sum(row)}")
print()

# Сумма каждого столбца
print("Сумма каждого столбца:")
for col_idx in range(len(matrix[0])):
    col_sum = sum(row[col_idx] for row in matrix)
    print(f"  Столбец {col_idx}: {col_sum}")
print()

# ============================================================================
# ЧАСТЬ 6: LIST COMPREHENSIONS ДЛЯ ВЛОЖЕННЫХ СПИСКОВ
# ============================================================================

print(rasdelitel)
print("ЧАСТЬ 6: LIST COMPREHENSIONS")
print(rasdelitel)
print()

# --- Создание ---

print("1. Создание вложенных списков")
print(rasdelitel)

# Таблица умножения
multiplication_table = [[i * j for j in range(1, 6)] for i in range(1, 6)]
print("Таблица умножения 5x5:")
for row in multiplication_table:
    print(f"  {row}")
print()

# Шахматная доска (True/False для черных/белых клеток)
chessboard = [[(i + j) % 2 == 0 for j in range(8)] for i in range(8)]
print("Шахматная доска (True = белая клетка):")
for row in chessboard:
    print("  " + "".join(['#' if cell else '.' for cell in row]))
print()

# --- Фильтрация ---

print("2. Фильтрация элементов")
print(rasdelitel)

matrix = [
    [1, 2, 3, 4, 5],
    [6, 7, 8, 9, 10],
    [11, 12, 13, 14, 15]
]

# Получить только четные элементы из каждой строки
even_elements = [[x for x in row if x % 2 == 0] for row in matrix]
print("Четные элементы из каждой строки:")
for row in even_elements:
    print(f"  {row}")
print()

# Строки, в которых все элементы больше 5
filtered_rows = [row for row in matrix if all(x > 5 for x in row)]
print("Строки, где все элементы > 5:")
for row in filtered_rows:
    print(f"  {row}")
print()

# --- Преобразование ---

print("3. Преобразование элементов")
print(rasdelitel)

# Возведение каждого элемента в квадрат
squared = [[x**2 for x in row] for row in matrix]
print("Квадраты элементов:")
for row in squared:
    print(f"  {row}")
print()

# --- Уплощение (flattening) ---

print("4. Уплощение вложенного списка")
print(rasdelitel)

nested = [[1, 2, 3], [4, 5], [6, 7, 8, 9]]
print(f"Вложенный список: {nested}")

# Уплощение в один список
flattened = [element for row in nested for element in row]
print(f"Уплощенный список: {flattened}")
print()

# С условием
flattened_even = [x for row in nested for x in row if x % 2 == 0]
print(f"Только четные элементы: {flattened_even}")
print()

# --- Условная логика ---

print("5. Условная логика в comprehensions")
print(rasdelitel)

# Замена отрицательных значений на 0
matrix_with_neg = [
    [5, -2, 8],
    [-3, 7, -1],
    [4, -6, 9]
]

print("Исходная матрица:")
for row in matrix_with_neg:
    print(f"  {row}")

# Заменяем отрицательные на 0
cleaned = [[x if x >= 0 else 0 for x in row] for row in matrix_with_neg]
print("\nПосле замены отрицательных на 0:")
for row in cleaned:
    print(f"  {row}")
print()

# ============================================================================
# ЧАСТЬ 7: КОПИРОВАНИЕ ВЛОЖЕННЫХ СПИСКОВ
# ============================================================================

print(rasdelitel)
print("ЧАСТЬ 7: КОПИРОВАНИЕ ВЛОЖЕННЫХ СПИСКОВ")
print(rasdelitel)
print()

# --- Проблема с поверхностным копированием ---

print("1. Проблема поверхностного копирования")
print(rasdelitel)

original = [[1, 2, 3], [4, 5, 6]]
print(f"Оригинальный список: {original}")

# Поверхностная копия
shallow = original.copy()
shallow[0][0] = 999

print(f"\nПосле shallow[0][0] = 999:")
print(f"  Оригинал: {original}")
print(f"  Копия:    {shallow}")
print("  => Оригинал тоже изменился!")
print()

# Объяснение
print("ОБЪЯСНЕНИЕ:")
print("  copy() создает новый внешний список,")
print("  но внутренние списки - это ссылки на те же объекты!")
print()

# --- Глубокое копирование ---

print("2. Глубокое копирование (deep copy)")
print(rasdelitel)

import copy

original = [[1, 2, 3], [4, 5, 6]]
print(f"Оригинальный список: {original}")

# Глубокая копия
deep = copy.deepcopy(original)
deep[0][0] = 999

print(f"\nПосле deep[0][0] = 999:")
print(f"  Оригинал: {original}")
print(f"  Копия:    {deep}")
print("  => Оригинал НЕ изменился!")
print()

# --- Альтернативные способы копирования ---

print("3. Альтернативные способы")
print(rasdelitel)

original = [[1, 2], [3, 4]]

# Способ 1: list comprehension
copy1 = [row[:] for row in original]
copy1[0][0] = 111

print(f"Способ 1: [row[:] for row in original]")
print(f"  Оригинал: {original}")
print(f"  Копия:    {copy1}")
print()

# Способ 2: метод copy для каждой строки
copy2 = [row.copy() for row in original]
copy2[0][1] = 222

print(f"Способ 2: [row.copy() for row in original]")
print(f"  Оригинал: {original}")
print(f"  Копия:    {copy2}")
print()

# ============================================================================
# ЧАСТЬ 8: ПРАКТИЧЕСКИЕ ПРИМЕРЫ
# ============================================================================

print(rasdelitel)
print("ЧАСТЬ 8: ПРАКТИЧЕСКИЕ ПРИМЕРЫ")
print(rasdelitel)
print()

# --- Пример 1: Крестики-нолики ---

print("ПРИМЕР 1: Игровое поле крестиков-ноликов")
print(rasdelitel)

# Создаем пустое поле 3x3
board = [[' ' for _ in range(3)] for _ in range(3)]

# Функция отображения поля
def print_board(board):
    for i, row in enumerate(board):
        print('  ' + ' | '.join(row))
        if i < len(board) - 1:
            print('  ' + '-' * 9)

print("Начальное поле:")
print_board(board)
print()

# Делаем ходы
board[0][0] = 'X'
board[1][1] = 'O'
board[0][2] = 'X'
board[2][1] = 'O'
board[0][1] = 'X'

print("После нескольких ходов:")
print_board(board)
print()

# Проверка выигрыша по первой строке
if all(cell == 'X' for cell in board[0]):
    print("X выиграл по первой строке!")
print()

# --- Пример 2: Таблица оценок ---

print("ПРИМЕР 2: Таблица оценок студентов")
print(rasdelitel)

# Оценки: [Имя, Математика, Физика, Химия]
grades = [
    ['Иван', 85, 90, 78],
    ['Мария', 92, 88, 95],
    ['Петр', 78, 82, 80],
    ['Анна', 95, 92, 98]
]

print("Таблица оценок:")
print(f"{'Имя':<10} {'Математика':>12} {'Физика':>10} {'Химия':>10} {'Средний':>10}")
print(rasdelitel)

for student in grades:
    name = student[0]
    scores = student[1:]
    average = sum(scores) / len(scores)
    print(f"{name:<10} {scores[0]:>12} {scores[1]:>10} {scores[2]:>10} {average:>10.2f}")
print()

# Средний балл по каждому предмету
print("Средний балл по предметам:")
subjects = ['Математика', 'Физика', 'Химия']
for i, subject in enumerate(subjects, 1):
    avg = sum(student[i] for student in grades) / len(grades)
    print(f"  {subject}: {avg:.2f}")
print()

# Лучший студент
best_student = max(grades, key=lambda x: sum(x[1:]) / len(x[1:]))
print(f"Лучший студент: {best_student[0]} (средний балл: {sum(best_student[1:]) / len(best_student[1:]):.2f})")
print()

# --- Пример 3: Спиральная матрица ---

print("ПРИМЕР 3: Спиральное заполнение матрицы")
print(rasdelitel)

def create_spiral_matrix(n):
    """Создает матрицу nxn, заполненную числами по спирали"""
    matrix = [[0] * n for _ in range(n)]
    
    num = 1
    top, bottom = 0, n - 1
    left, right = 0, n - 1
    
    while top <= bottom and left <= right:
        # Заполняем верхнюю строку слева направо
        for col in range(left, right + 1):
            matrix[top][col] = num
            num += 1
        top += 1
        
        # Заполняем правый столбец сверху вниз
        for row in range(top, bottom + 1):
            matrix[row][right] = num
            num += 1
        right -= 1
        
        # Заполняем нижнюю строку справа налево
        if top <= bottom:
            for col in range(right, left - 1, -1):
                matrix[bottom][col] = num
                num += 1
            bottom -= 1
        
        # Заполняем левый столбец снизу вверх
        if left <= right:
            for row in range(bottom, top - 1, -1):
                matrix[row][left] = num
                num += 1
            left += 1
    
    return matrix

spiral = create_spiral_matrix(5)
print("Спиральная матрица 5x5:")
for row in spiral:
    print('  ' + ' '.join(f'{x:3}' for x in row))
print()

# --- Пример 4: Поиск пути в лабиринте ---

print("ПРИМЕР 4: Представление лабиринта")
print(rasdelitel)

# 0 = проход, 1 = стена, 2 = начало, 3 = выход
maze = [
    [2, 0, 1, 0, 0],
    [0, 0, 1, 0, 1],
    [1, 0, 0, 0, 0],
    [0, 1, 1, 1, 0],
    [0, 0, 0, 0, 3]
]

print("Лабиринт (S=старт, E=выход, #=стена, .=проход):")
symbols = {0: '.', 1: '#', 2: 'S', 3: 'E'}
for row in maze:
    print('  ' + ' '.join(symbols[cell] for cell in row))
print()

# Поиск стартовой и конечной позиций
for i, row in enumerate(maze):
    for j, cell in enumerate(row):
        if cell == 2:
            start = (i, j)
        elif cell == 3:
            end = (i, j)

print(f"Старт: {start}")
print(f"Выход: {end}")
print()

# --- Пример 5: Изображение (ASCII art) ---

print("ПРИМЕР 5: ASCII-арт с помощью вложенных списков")
print(rasdelitel)

# Создаем простое изображение сердца
heart = [
    [0, 1, 1, 0, 0, 0, 1, 1, 0],
    [1, 1, 1, 1, 0, 1, 1, 1, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1],
    [0, 1, 1, 1, 1, 1, 1, 1, 0],
    [0, 0, 1, 1, 1, 1, 1, 0, 0],
    [0, 0, 0, 1, 1, 1, 0, 0, 0],
    [0, 0, 0, 0, 1, 0, 0, 0, 0]
]

print("Сердечко:")
for row in heart:
    print('  ' + ''.join(['*' if cell else ' ' for cell in row]))
print()

# --- Пример 6: Генерация паскалева треугольника ---

print("ПРИМЕР 6: Треугольник Паскаля")
print(rasdelitel)

def generate_pascal_triangle(n):
    """Генерирует первые n строк треугольника Паскаля"""
    triangle = []
    
    for i in range(n):
        row = [1]  # Каждая строка начинается с 1
        
        if i > 0:
            # Вычисляем внутренние элементы
            for j in range(1, i):
                row.append(triangle[i-1][j-1] + triangle[i-1][j])
            row.append(1)  # Каждая строка заканчивается 1
        
        triangle.append(row)
    
    return triangle

pascal = generate_pascal_triangle(8)
print("Треугольник Паскаля (8 строк):")
for i, row in enumerate(pascal):
    # Центрируем вывод
    print('  ' + ' ' * (8 - i) + ' '.join(f'{x:3}' for x in row))
print()

# ============================================================================
# ИТОГОВАЯ ШПАРГАЛКА
# ============================================================================

print(rasdelitel)
print("ШПАРГАЛКА ПО ВЛОЖЕННЫМ СПИСКАМ")
print(rasdelitel)
print()

cheatsheet = """
СОЗДАНИЕ:
  Явное:         [[1, 2], [3, 4], [5, 6]]
  Циклы:         [[0 for j in range(cols)] for i in range(rows)]
  ПРАВИЛЬНО:     [[0] * 3 for _ in range(3)]
  НЕПРАВИЛЬНО:   [[0] * 3] * 3  # Создает ссылки!

ДОСТУП:
  Элемент:       matrix[i][j]
  Строка:        matrix[i]
  Столбец:       [row[j] for row in matrix]
  Диагональ:     [matrix[i][i] for i in range(size)]

ИЗМЕНЕНИЕ:
  Элемент:       matrix[i][j] = value
  Строка:        matrix[i] = [new, values]
  Добавить строку: matrix.append([new, row])
  Вставить строку: matrix.insert(index, [new, row])

ИТЕРАЦИЯ:
  По строкам:    for row in matrix:
  По элементам:  for row in matrix:
                     for elem in row:
  С индексами:   for i, row in enumerate(matrix):
                     for j, elem in enumerate(row):

ОПЕРАЦИИ:
  Сложение:      [[a[i][j] + b[i][j] for j in ...] for i in ...]
  Умножение:     [[x * scalar for x in row] for row in matrix]
  Транспонир.:   [[matrix[i][j] for i in ...] for j in ...]
  Уплощение:     [x for row in matrix for x in row]

КОПИРОВАНИЕ:
  Поверхностное: matrix.copy()  # НЕ копирует внутренние списки!
  Глубокое:      copy.deepcopy(matrix)
  Через LC:      [row[:] for row in matrix]

ТИПИЧНЫЕ ОШИБКИ:
  1. [[0] * 3] * 3 - создает ссылки на один список
  2. matrix.copy() - не копирует вложенные списки
  3. Забыть проверить размеры при операциях
  4. Перепутать индексы [строка][столбец]
"""

print(cheatsheet)

print(rasdelitel)
print("КОНЕЦ ПРИМЕРОВ")
print(rasdelitel)
