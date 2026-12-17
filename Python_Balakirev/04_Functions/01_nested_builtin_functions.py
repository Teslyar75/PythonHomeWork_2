"""
Примеры вложенных вызовов стандартных функций Python
"""

# ========== Комбинации с abs() ==========

# Пример 1: abs() + max()
# Находим максимальное по модулю значение
result1 = max(abs(-15), abs(10), abs(-20))
print(f"max(abs(-15), abs(10), abs(-20)) = {result1}")  # 20

# Пример 2: abs() + min() + round()
# Округляем минимальное из абсолютных значений
numbers = [-3.7, 2.3, -1.9, 4.2]
result2 = round(min(abs(x) for x in numbers), 1)
print(f"Минимальное по модулю округлённое: {result2}")  # 1.9

# Пример 3: abs() внутри sum()
# Сумма абсолютных значений
values = [-5, 10, -3, 8, -12]
result3 = sum(abs(x) for x in values)
print(f"Сумма модулей: {result3}")  # 38


# ========== Комбинации с round() ==========

# Пример 4: round() + max()
# Округляем максимальное значение
result4 = round(max(3.14, 2.71, 9.87), 1)
print(f"round(max(3.14, 2.71, 9.87), 1) = {result4}")  # 9.9

# Пример 5: round() + abs() + min()
# Округляем абсолютное значение минимума
result5 = round(abs(min(-7.8, -3.2, -12.5)))
print(f"round(abs(min(-7.8, -3.2, -12.5))) = {result5}")  # 12

# Пример 6: Вложенный round() для нескольких значений
# Округление каждого элемента с помощью map
data = [3.14159, 2.71828, 1.41421]
result6 = list(map(lambda x: round(x, 2), data))
print(f"Округлённые значения: {result6}")  # [3.14, 2.72, 1.41]


# ========== Комбинации с min() и max() ==========

# Пример 7: max() + min()
# Находим максимум из минимумов подсписков
lists = [[5, 2, 8], [1, 9, 3], [7, 4, 6]]
result7 = max(min(sublist) for sublist in lists)
print(f"Максимум из минимумов: {result7}")  # 2

# Пример 8: min() + max() + abs()
# Минимум из максимальных абсолютных значений
groups = [[-5, 3, -8], [2, -10, 4], [-1, 6, -3]]
result8 = min(max(abs(x) for x in group) for group in groups)
print(f"Минимум из максимальных модулей: {result8}")  # 6

# Пример 9: Ограничение значения (clamp function)
# Используем min() и max() для ограничения диапазона
def clamp(value, min_val, max_val):
    """Ограничивает значение заданным диапазоном"""
    return max(min_val, min(value, max_val))

print(f"clamp(15, 0, 10) = {clamp(15, 0, 10)}")  # 10
print(f"clamp(-5, 0, 10) = {clamp(-5, 0, 10)}")  # 0
print(f"clamp(7, 0, 10) = {clamp(7, 0, 10)}")    # 7


# ========== Комбинации с len() ==========

# Пример 10: max() + len()
# Находим длину самого длинного слова
words = ["Python", "программирование", "код", "функция"]
result10 = max(len(word) for word in words)
print(f"Длина самого длинного слова: {result10}")  # 16

# Пример 11: min() + len() + abs()
# Минимальная разница длин строк от среднего значения
strings = ["hi", "hello", "hey", "greetings"]
avg_len = sum(len(s) for s in strings) / len(strings)
result11 = min(abs(len(s) - avg_len) for s in strings)
print(f"Минимальное отклонение от средней длины: {result11}")


# ========== Комбинации с pow() и другими ==========

# Пример 12: abs() + pow() + round()
# Округление абсолютного значения степени
base, exponent = -2.5, 3
result12 = round(abs(pow(base, exponent)), 2)
print(f"round(abs(pow({base}, {exponent})), 2) = {result12}")  # 15.62

# Пример 13: max() + pow()
# Максимальное значение из возведённых в степень чисел
bases = [2, 3, 4]
result13 = max(pow(x, 2) for x in bases)
print(f"Максимальный квадрат: {result13}")  # 16


# ========== Комбинации с sum() ==========

# Пример 14: sum() + abs() + round()
# Округлённая сумма абсолютных значений
mixed_nums = [-2.7, 3.2, -1.5, 4.8, -6.1]
result14 = round(sum(abs(x) for x in mixed_nums), 1)
print(f"Округлённая сумма модулей: {result14}")  # 18.3

# Пример 15: round() + sum() + pow()
# Округление суммы квадратов (используется в евклидовом расстоянии)
coords = [3, 4]
result15 = round(pow(sum(pow(x, 2) for x in coords), 0.5), 2)
print(f"Евклидово расстояние: {result15}")  # 5.0


# ========== Комбинации с sorted() и reversed() ==========

# Пример 16: max() + sorted() + abs()
# Максимальное значение из отсортированных по модулю
nums = [-10, 5, -3, 8, -15]
sorted_abs = sorted(nums, key=abs)
result16 = max(abs(x) for x in sorted_abs[-3:])  # 3 наибольших по модулю
print(f"Максимум из топ-3 по модулю: {result16}")  # 15

# Пример 17: Вложенные функции с list comprehension
# Округление средних значений подсписков
matrix = [[1.2, 2.8, 3.5], [4.1, 5.9, 6.3], [7.7, 8.2, 9.6]]
result17 = [round(sum(row) / len(row), 1) for row in matrix]
print(f"Средние значения строк: {result17}")  # [2.5, 5.4, 8.5]


# ========== Сложные вложенные комбинации ==========

# Пример 18: Многоуровневая вложенность
# Находим округлённый минимум из максимумов абсолютных значений
data_sets = [
    [[-1.5, 2.7], [-3.2, 4.1]],
    [[5.8, -6.3], [7.2, -8.9]],
    [[-9.1, 10.4], [11.7, -12.3]]
]
result18 = round(
    min(
        max(
            abs(num) for row in dataset for num in row
        ) for dataset in data_sets
    )
)
print(f"Сложная вложенная операция: {result18}")  # 6

# Пример 19: Нормализация значений с использованием нескольких функций
# Приводим значения к диапазону [0, 1]
original = [-5, 0, 10, 15, -3]
min_val = min(original)
max_val = max(original)
normalized = [round((x - min_val) / (max_val - min_val), 2) for x in original]
print(f"Нормализованные значения: {normalized}")  # [0.0, 0.25, 0.75, 1.0, 0.1]

# Пример 20: Статистическая функция - среднее абсолютное отклонение
# Использует множественные вложенные функции
def mean_absolute_deviation(numbers):
    """Вычисляет среднее абсолютное отклонение"""
    mean = sum(numbers) / len(numbers)
    mad = sum(abs(x - mean) for x in numbers) / len(numbers)
    return round(mad, 2)

test_data = [2, 4, 6, 8, 10]
result20 = mean_absolute_deviation(test_data)
print(f"Среднее абсолютное отклонение: {result20}")  # 2.4


# ========== Практические примеры ==========

# Пример 21: Функция для нахождения ближайшего числа к целевому
def find_closest(numbers, target):
    """Находит число из списка, ближайшее к целевому значению"""
    return min(numbers, key=lambda x: abs(x - target))

nums_list = [10, 25, 30, 45, 60]
target_num = 28
result21 = find_closest(nums_list, target_num)
print(f"Ближайшее к {target_num}: {result21}")  # 30

# Пример 22: Вычисление среднеквадратичного отклонения (упрощённо)
def simple_std_dev(data):
    """Упрощённое стандартное отклонение"""
    mean = sum(data) / len(data)
    variance = sum(pow(x - mean, 2) for x in data) / len(data)
    return round(pow(variance, 0.5), 2)

dataset = [2, 4, 4, 4, 5, 5, 7, 9]
result22 = simple_std_dev(dataset)
print(f"Стандартное отклонение: {result22}")  # 2.0

print("\n[OK] Все примеры выполнены успешно!")
