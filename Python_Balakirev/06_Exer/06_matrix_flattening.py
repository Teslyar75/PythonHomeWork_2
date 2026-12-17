"""
РАСПАКОВКА (ВЫРАВНИВАНИЕ) МАТРИЦ В PYTHON

Распаковка матрицы (flattening) - это преобразование двумерной (или многомерной)
матрицы в одномерный список.

Например:
  [[1, 2, 3],      →  [1, 2, 3, 4, 5, 6, 7, 8, 9]
   [4, 5, 6],
   [7, 8, 9]]

СПОСОБЫ РАСПАКОВКИ:
✓ Вложенные циклы
✓ List comprehension
✓ Встроенные функции
✓ Рекурсия (для многомерных матриц)
"""

rasdelitel = "─" * 80
print(rasdelitel)
print("РАСПАКОВКА МАТРИЦ - ПРИМЕРЫ И МЕТОДЫ")
print(rasdelitel)


# ============================================================================
# ПРИМЕР 1: БАЗОВАЯ РАСПАКОВКА С ВЛОЖЕННЫМИ ЦИКЛАМИ
# ============================================================================
print("\n" + "─" * 80)
print("ПРИМЕР 1: БАЗОВАЯ РАСПАКОВКА С ВЛОЖЕННЫМИ ЦИКЛАМИ")
print("─" * 80)

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print("  Исходная матрица:")
for row in matrix:
    print(f"    {row}")

# Распаковка с помощью вложенных цикл ов
flattened = []
for row in matrix:
    for element in row:
        flattened.append(element)

print(f"\n  Распакованная матрица: {flattened}")


# ============================================================================
# ПРИМЕР 2: РАСПАКОВКА С LIST COMPREHENSION (БОЛЕЕ ПИТОНИЧНО)
# ============================================================================
print("\n" + "─" * 80)
print("ПРИМЕР 2: РАСПАКОВКА С LIST COMPREHENSION")
print("─" * 80)

matrix = [
    [1, 2, 3],
    [4, 5, 6]
]

print("  Исходная матрица:")
for row in matrix:
    print(f"    {row}")

# Способ 1: Двойной list comprehension
flattened = [element for row in matrix for element in row]

print(f"  Распакованная (способ 1): {flattened}")

# Способ 2: С использованием sum() и пустого списка
flattened2 = sum(matrix, [])

print(f"  Распакованная (способ 2, sum): {flattened2}")


# ============================================================================
# ПРИМЕР 3: РАСПАКОВКА С СОХРАНЕНИЕМ ИНДЕКСОВ
# ============================================================================
print("\n" + "─" * 80)
print("ПРИМЕР 3: РАСПАКОВКА С СОХРАНЕНИЕМ ИНДЕКСОВ")
print("─" * 80)

matrix = [
    [10, 20, 30],
    [40, 50, 60]
]

print("  Исходная матрица:")
for i, row in enumerate(matrix):
    print(f"    Строка {i}: {row}")

# Распаковка с сохранением позиции
flattened_with_indices = []
for i, row in enumerate(matrix):
    for j, element in enumerate(row):
        flattened_with_indices.append({
            'value': element,
            'row': i,
            'col': j
        })

print("\n  Распакованная с индексами:")
for item in flattened_with_indices:
    print(f"    Значение {item['value']} было на позиции [{item['row']}][{item['col']}]")


# ============================================================================
# ПРИМЕР 4: РАСПАКОВКА В ОПРЕДЕЛЕННОМ ПОРЯДКЕ
# ============================================================================
print("\n" + "─" * 80)
print("ПРИМЕР 4: РАСПАКОВКА В РАЗНЫХ ПОРЯДКАХ")
print("─" * 80)

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print("  Исходная матрица:")
for row in matrix:
    print(f"    {row}")

# По строкам (row-major order) - обычный порядок
flattened_rows = []
for row in matrix:
    flattened_rows.extend(row)  # extend добавляет все элементы списка

print(f"\n  По строкам (row-major): {flattened_rows}")

# По столбцам (column-major order)
flattened_cols = []
for j in range(len(matrix[0])):  # Количество столбцов
    for i in range(len(matrix)):  # Количество строк
        flattened_cols.append(matrix[i][j])

print(f"  По столбцам (column-major): {flattened_cols}")


# ============================================================================
# ПРИМЕР 5: РАСПАКОВКА С УСЛОВИЕМ (ФИЛЬТРАЦИЯ)
# ============================================================================
print("\n" + "─" * 80)
print("ПРИМЕР 5: РАСПАКОВКА С УСЛОВИЕМ")
print("─" * 80)

matrix = [
    [1, 2, 3, 4],
    [5, 6, 7, 8],
    [9, 10, 11, 12]
]

print("  Исходная матрица:")
for row in matrix:
    print(f"    {row}")

# Распаковка только четных чисел
flattened_even = [element for row in matrix for element in row if element % 2 == 0]

print(f"\n  Только четные числа: {flattened_even}")

# Распаковка чисел больше 5
flattened_greater = [element for row in matrix for element in row if element > 5]

print(f"  Числа больше 5: {flattened_greater}")


# ============================================================================
# ПРИМЕР 6: РАСПАКОВКА НЕПРАВИЛЬНОЙ МАТРИЦЫ (РАЗНАЯ ДЛИНА СТРОК)
# ============================================================================
print("\n" + "─" * 80)
print("ПРИМЕР 6: РАСПАКОВКА НЕПРАВИЛЬНОЙ МАТРИЦЫ")
print("─" * 80)

irregular_matrix = [
    [1, 2],
    [3, 4, 5],
    [6],
    [7, 8, 9, 10]
]

print("  Исходная матрица (разная длина строк):")
for i, row in enumerate(irregular_matrix):
    print(f"    Строка {i}: {row}")

# Распаковка работает так же
flattened_irregular = [element for row in irregular_matrix for element in row]

print(f"\n  Распакованная: {flattened_irregular}")


# ============================================================================
# ПРИМЕР 7: РАСПАКОВКА ТРЕХМЕРНОЙ МАТРИЦЫ
# ============================================================================
print("\n" + "─" * 80)
print("ПРИМЕР 7: РАСПАКОВКА ТРЕХМЕРНОЙ МАТРИЦЫ")
print("─" * 80)

cube = [
    [[1, 2], [3, 4]],
    [[5, 6], [7, 8]]
]

print("  Трехмерная матрица (куб):")
for i, layer in enumerate(cube):
    print(f"    Слой {i}: {layer}")

# Распаковка трех уровней
flattened_3d = []
for layer in cube:
    for row in layer:
        for element in row:
            flattened_3d.append(element)

print(f"\n  Распакованная: {flattened_3d}")

# С list comprehension
flattened_3d_lc = [element for layer in cube for row in layer for element in row]

print(f"  С list comprehension: {flattened_3d_lc}")


# ============================================================================
# ПРИМЕР 8: РЕКУРСИВНАЯ РАСПАКОВКА (ДЛЯ ЛЮБОЙ ВЛОЖЕННОСТИ)
# ============================================================================
print("\n" + "─" * 80)
print("ПРИМЕР 8: РЕКУРСИВНАЯ РАСПАКОВКА")
print("─" * 80)

def flatten_recursive(nested_list):
    """
    Рекурсивная распаковка списка любой вложенности
    """
    result = []
    for item in nested_list:
        if isinstance(item, list):
            # Если элемент - список, распаковываем его рекурсивно
            result.extend(flatten_recursive(item))
        else:
            # Если элемент - не список, добавляем его
            result.append(item)
    return result

# Тестирование на разных структурах
test_cases = [
    [[1, 2], [3, 4]],  # 2D
    [[[1, 2], [3, 4]], [[5, 6], [7, 8]]],  # 3D
    [1, [2, [3, [4, 5]]]],  # Смешанная вложенность
]

for i, test in enumerate(test_cases):
    print(f"  Тест {i+1}: {test}")
    flattened = flatten_recursive(test)
    print(f"    Распаковано: {flattened}")


# ============================================================================
# ПРИМЕР 9: РАСПАКОВКА С ГРУППИРОВКОЙ
# ============================================================================
print("\n" + "─" * 80)
print("ПРИМЕР 9: РАСПАКОВКА С ГРУППИРОВКОЙ")
print("─" * 80)

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print("  Исходная матрица:")
for row in matrix:
    print(f"    {row}")

# Группировка по строкам (каждая строка остается отдельным списком)
grouped_by_rows = [row for row in matrix]

print(f"\n  Группировка по строкам: {grouped_by_rows}")

# Группировка по столбцам
grouped_by_cols = []
for j in range(len(matrix[0])):
    col = [matrix[i][j] for i in range(len(matrix))]
    grouped_by_cols.append(col)

print(f"  Группировка по столбцам: {grouped_by_cols}")


# ============================================================================
# ПРИМЕР 10: РАСПАКОВКА С ПРЕОБРАЗОВАНИЕМ
# ============================================================================
print("\n" + "─" * 80)
print("ПРИМЕР 10: РАСПАКОВКА С ПРЕОБРАЗОВАНИЕМ")
print("─" * 80)

matrix = [
    [1, 2, 3],
    [4, 5, 6]
]

print("  Исходная матрица:")
for row in matrix:
    print(f"    {row}")

# Распаковка с преобразованием в строки
flattened_strings = [str(element) for row in matrix for element in row]

print(f"\n  Как строки: {flattened_strings}")

# Распаковка с умножением на 2
flattened_doubled = [element * 2 for row in matrix for element in row]

print(f"  Умноженные на 2: {flattened_doubled}")


# ============================================================================
# ПРИМЕР 11: РАСПАКОВКА С ПОДСЧЕТОМ
# ============================================================================
print("\n" + "─" * 80)
print("ПРИМЕР 11: РАСПАКОВКА С ПОДСЧЕТОМ")
print("─" * 80)

matrix = [
    [1, 2, 2],
    [3, 2, 4],
    [2, 5, 6]
]

print("  Исходная матрица:")
for row in matrix:
    print(f"    {row}")

# Распаковка и подсчет элементов
flattened = [element for row in matrix for element in row]

print(f"\n  Распакованная: {flattened}")
print(f"  Количество элементов: {len(flattened)}")
print(f"  Сумма элементов: {sum(flattened)}")
print(f"  Максимальный элемент: {max(flattened)}")
print(f"  Минимальный элемент: {min(flattened)}")

# Подсчет конкретного элемента
target = 2
count = flattened.count(target)
print(f"  Количество элементов '{target}': {count}")


# ============================================================================
# ПРИМЕР 12: РАСПАКОВКА С УДАЛЕНИЕМ ДУБЛИКАТОВ
# ============================================================================
print("\n" + "─" * 80)
print("ПРИМЕР 12: РАСПАКОВКА С УДАЛЕНИЕМ ДУБЛИКАТОВ")
print("─" * 80)

matrix = [
    [1, 2, 3],
    [2, 3, 4],
    [3, 4, 5]
]

print("  Исходная матрица:")
for row in matrix:
    print(f"    {row}")

# Распаковка с сохранением порядка (без дубликатов)
flattened_unique = []
seen = set()
for row in matrix:
    for element in row:
        if element not in seen:
            flattened_unique.append(element)
            seen.add(element)

print(f"\n  Без дубликатов (с сохранением порядка): {flattened_unique}")

# Или проще с преобразованием в множество (но порядок теряется)
flattened_set = list(set(element for row in matrix for element in row))

print(f"  Без дубликатов (через set, порядок может измениться): {sorted(flattened_set)}")


# ============================================================================
# ПРИМЕР 13: РАСПАКОВКА ПО ДИАГОНАЛЯМ
# ============================================================================
print("\n" + "─" * 80)
print("ПРИМЕР 13: РАСПАКОВКА ПО ДИАГОНАЛЯМ")
print("─" * 80)

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print("  Исходная матрица:")
for row in matrix:
    print(f"    {row}")

# Главная диагональ (слева направо, сверху вниз)
main_diagonal = [matrix[i][i] for i in range(len(matrix))]

print(f"\n  Главная диагональ: {main_diagonal}")

# Побочная диагональ (справа налево, сверху вниз)
side_diagonal = [matrix[i][len(matrix)-1-i] for i in range(len(matrix))]

print(f"  Побочная диагональ: {side_diagonal}")


# ============================================================================
# ПРИМЕР 14: РАСПАКОВКА В СПИРАЛЬНОМ ПОРЯДКЕ
# ============================================================================
print("\n" + "─" * 80)
print("ПРИМЕР 14: РАСПАКОВКА В СПИРАЛЬНОМ ПОРЯДКЕ")
print("─" * 80)

def spiral_flatten(matrix):
    """
    Распаковка матрицы в спиральном порядке (по часовой стрелке)
    """
    if not matrix or not matrix[0]:
        return []
    
    result = []
    top, bottom = 0, len(matrix) - 1
    left, right = 0, len(matrix[0]) - 1
    
    while top <= bottom and left <= right:
        # Верхняя строка слева направо
        for j in range(left, right + 1):
            result.append(matrix[top][j])
        top += 1
        
        # Правый столбец сверху вниз
        for i in range(top, bottom + 1):
            result.append(matrix[i][right])
        right -= 1
        
        # Нижняя строка справа налево
        if top <= bottom:
            for j in range(right, left - 1, -1):
                result.append(matrix[bottom][j])
            bottom -= 1
        
        # Левый столбец снизу вверх
        if left <= right:
            for i in range(bottom, top - 1, -1):
                result.append(matrix[i][left])
            left += 1
    
    return result

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print("  Исходная матрица:")
for row in matrix:
    print(f"    {row}")

spiral = spiral_flatten(matrix)
print(f"\n  В спиральном порядке: {spiral}")


# ============================================================================
# ПРИМЕР 15: СРАВНЕНИЕ МЕТОДОВ РАСПАКОВКИ
# ============================================================================
print("\n" + "─" * 80)
print("ПРИМЕР 15: СРАВНЕНИЕ МЕТОДОВ")
print("─" * 80)

matrix = [
    [1, 2, 3],
    [4, 5, 6]
]

print("  Исходная матрица:")
for row in matrix:
    print(f"    {row}")

print("\n  Разные способы распаковки:")

# Способ 1: Вложенные циклы
result1 = []
for row in matrix:
    for element in row:
        result1.append(element)
print(f"    1. Вложенные циклы: {result1}")

# Способ 2: List comprehension
result2 = [element for row in matrix for element in row]
print(f"    2. List comprehension: {result2}")

# Способ 3: sum() с пустым списком
result3 = sum(matrix, [])
print(f"    3. sum(matrix, []): {result3}")

# Способ 4: extend в цикле
result4 = []
for row in matrix:
    result4.extend(row)
print(f"    4. extend(): {result4}")

# Способ 5: itertools.chain (для больших матриц эффективнее)
from itertools import chain
result5 = list(chain.from_iterable(matrix))
print(f"    5. itertools.chain: {result5}")


# ============================================================================
# ПРАКТИЧЕСКОЕ ПРИМЕНЕНИЕ: ОБРАБОТКА ИЗОБРАЖЕНИЙ
# ============================================================================
print("\n" + "─" * 80)
print("ПРАКТИЧЕСКОЕ ПРИМЕНЕНИЕ: ОБРАБОТКА ИЗОБРАЖЕНИЙ")
print("─" * 80)

print("""
  В обработке изображений матрица пикселей часто распаковывается:
  
  # Представление изображения как матрицы RGB значений
  image = [
      [[255, 0, 0], [0, 255, 0], [0, 0, 255]],
      [[255, 255, 0], [255, 0, 255], [0, 255, 255]]
  ]
  
  # Распаковка для обработки
  pixels = [pixel for row in image for pixel in row]
  
  # Или извлечение только одного канала (например, красного)
  red_channel = [pixel[0] for row in image for pixel in row]
""")


# ============================================================================
# РЕКОМЕНДАЦИИ
# ============================================================================
print("\n" + rasdelitel)
print("РЕКОМЕНДАЦИИ")
print(rasdelitel)

print("""
✓ ВЫБОР МЕТОДА:

  1. List comprehension - самый питоничный и читаемый
  2. Вложенные циклы - для начинающих, более понятный
  3. itertools.chain - для больших матриц (более эффективен)
  4. Рекурсия - для матриц произвольной вложенности

✓ ПРОИЗВОДИТЕЛЬНОСТЬ:

  • List comprehension обычно быстрее вложенных циклов
  • itertools.chain эффективен для больших данных
  • sum(matrix, []) может быть медленным для больших матриц

✓ ПРАКТИЧЕСКИЕ СОВЕТЫ:

  1. Для простых случаев используйте list comprehension
  2. Для сложной логики используйте вложенные циклы
  3. Для многомерных структур используйте рекурсию
  4. Для больших данных рассмотрите NumPy (numpy.flatten())

✓ ВАЖНО:

  • Распаковка создает новый список (не изменяет исходную матрицу)
  • Порядок элементов зависит от способа распаковки
  • Для работы с изображениями используйте специализированные библиотеки
""")

print("\n" + rasdelitel)
print("КОНЕЦ РУКОВОДСТВА ПО РАСПАКОВКЕ МАТРИЦ")
print(rasdelitel)
