"""
ЦИКЛ WHILE В PYTHON - ПОЛНОЕ РУКОВОДСТВО

While - это цикл, который выполняется ДО ТЕХ ПОР, пока условие остается True.

СИНТАКСИС:
    while условие:
        # блок кода
        # ВАЖНО: должно быть изменение, ведущее к False

КОГДА ИСПОЛЬЗОВАТЬ:
✓ Валидация ввода пользователя
✓ Работа с потоками данных (файлы, сеть)
✓ Обход структур с указателями (связные списки, деревья)
✓ Игровые циклы и обработка событий
✓ Когда количество итераций заранее неизвестно

КОГДА НЕ ИСПОЛЬЗОВАТЬ:
✗ Если известно точное количество итераций → используйте for
✗ Для простого перебора списка → for более читаемый
"""

rasdelitel = "─" * 80
print(rasdelitel)
print("ЦИКЛ WHILE - ПРИМЕРЫ И РЕКОМЕНДАЦИИ")
print(rasdelitel)


# ============================================================================
# ПРИМЕР 1: БАЗОВЫЙ СЧЕТЧИК
# ============================================================================
print("\n" + rasdelitel)
print("ПРИМЕР 1: БАЗОВЫЙ СЧЕТЧИК")
print(rasdelitel)
print("Простейший случай - счет от 0 до N")
print()

count = 0
while count < 5:
    print(f"  Итерация {count}")
    count += 1
# В Python: while условие: (синтаксис с отступами, без скобок)
# В C, C++, C#, Go, JavaScript: while (условие) { } (со скобками)
# Python использует отступы вместо фигурных скобок для блоков кода
# Это делает код более читаемым и единообразным

print("\n⚠️  ЗАМЕЧАНИЕ: Для этого лучше использовать for count in range(5):")
print("  for count in range(5):")
print("      print(f'Итерация {count}')")


# ============================================================================
# ПРИМЕР 2: ВАЛИДАЦИЯ ВВОДА ПОЛЬЗОВАТЕЛЯ (ИДЕАЛЬНЫЙ СЛУЧАЙ ДЛЯ WHILE!)
# ============================================================================
print("\n" + rasdelitel)
print("ПРИМЕР 2: ВАЛИДАЦИЯ ВВОДА ПОЛЬЗОВАТЕЛЯ")
print(rasdelitel)
print("✓ ЭТО ИДЕАЛЬНОЕ ИСПОЛЬЗОВАНИЕ WHILE!")
print("Цикл продолжается, пока пользователь вводит некорректные данные")
print()

def get_positive_number(prompt="Введите положительное число: "):
    """Получить положительное число от пользователя"""
    while True:
        try:
            num = int(input(prompt))
            if num > 0:
                return num
            else:
                print("  ❌ Число должно быть положительным! Попробуйте еще раз.")
        except ValueError:
            print("  ❌ Ошибка! Введите целое число!")

# Демонстрация (закомментировано, так как требует ввода):
# result = get_positive_number()
# print(f"Вы ввели: {result}")


# ============================================================================
# ПРИМЕР 3: ПОИСК ЭЛЕМЕНТА В СПИСКЕ
# ============================================================================
print("\n" + rasdelitel)
print("ПРИМЕР 3: ПОИСК ЭЛЕМЕНТА В СПИСКЕ")
print(rasdelitel)

def find_element(lst, value):
    """Найти индекс элемента в списке, используя while"""
    index = 0
    while index < len(lst):
        if lst[index] == value:
            return index
        index += 1
    return -1  # Не найдено

numbers = [10, 20, 30, 40, 50]
search_value = 30

result = find_element(numbers, search_value)
if result != -1:
    print(f"  Элемент {search_value} найден на позиции {result}")
else:
    print(f"  Элемент {search_value} не найден")

print("\n⚠️  ЗАМЕЧАНИЕ: Лучше использовать встроенную функцию:")
print("  if search_value in numbers:")
print("      index = numbers.index(search_value)")


# ============================================================================
# ПРИМЕР 4: ОБРАБОТКА ФАЙЛОВОГО ПОТОКА
# ============================================================================
print("\n" + rasdelitel)
print("ПРИМЕР 4: ОБРАБОТКА ФАЙЛОВОГО ПОТОКА")
print(rasdelitel)
print("✓ КЛАССИЧЕСКИЙ ПАТТЕРН!")
print("Чтение файла построчно до конца (EOF)")
print()

def process_file_example(filename):
    """Демонстрация чтения файла с while"""
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            line_count = 0
            line = file.readline()
            while line:  # readline() возвращает пустую строку в конце файла
                line_count += 1
                print(f"  Строка {line_count}: {line.rstrip()}")
                line = file.readline()
            print(f"  Всего строк прочитано: {line_count}")
    except FileNotFoundError:
        print(f"  ⚠️  Файл '{filename}' не найден")

# Демонстрация:
print("  (Попытка чтения несуществующего файла)")
process_file_example("example.txt")


# ============================================================================
# ПРИМЕР 5: СИМУЛЯЦИЯ ПРОСТОЙ ИГРЫ
# ============================================================================
print("\n" + rasdelitel)
print("ПРИМЕР 5: ИГРОВОЙ ЦИКЛ - УГАДАЙ ЧИСЛО")
print(rasdelitel)
print("✓ ИДЕАЛЬНЫЙ СЛУЧАЙ: цикл до достижения победного условия")
print()

import random

def simple_game_demo():
    """Демонстрация игры 'Угадай число'"""
    secret = random.randint(1, 10)
    guess = None
    attempts = 0
    
    print("  Компьютер загадал число от 1 до 10")
    print("  Введите 0 для выхода из демо")
    print()
    
    while guess != secret:
        attempts += 1
        try:
            user_input = input("  Ваше число: ")
            guess = int(user_input)
            
            if guess == 0:
                print("  Вы вышли из игры")
                print(f"  Загаданное число было: {secret}")
                return
            
            if guess < secret:
                print("  ↑ Число больше!")
            elif guess > secret:
                print("  ↓ Число меньше!")
            else:
                print(f"  🎉 Правильно! Вы отгадали за {attempts} попыток!")
        except ValueError:
            print("  ❌ Введите корректное число!")
            attempts -= 1

# Демонстрация (закомментировано):
# simple_game_demo()


# ============================================================================
# ПРИМЕР 6: РАБОТА СО СВЯЗНЫМ СПИСКОМ
# ============================================================================
print("\n" + rasdelitel)
print("ПРИМЕР 6: ОБХОД СВЯЗНОГО СПИСКА (СТРУКТУРА ДАННЫХ)")
print(rasdelitel)
print("✓ КЛАССИЧЕСКОЕ ПРИМЕНЕНИЕ WHILE!")
print()

class Node:
    """Узел связного списка"""
    def __init__(self, value, next_node=None):
        self.value = value
        self.next_node = next_node

def print_linked_list(head):
    """Вывести все элементы связного списка"""
    current = head
    elements = []
    
    while current is not None:  # Идеальное условие для while!
        elements.append(str(current.value))
        current = current.next_node
    
    print("  " + " -> ".join(elements) + " -> None")

# Создание связного списка:
node3 = Node(30)
node2 = Node(20, node3)
node1 = Node(10, node2)

print("  Связный список: 10 -> 20 -> 30")
print("  Вывод с использованием while:")
print_linked_list(node1)


# ============================================================================
# ПРИМЕР 7: ОБРАТНЫЙ ОТСЧЕТ
# ============================================================================
print("\n" + rasdelitel)
print("ПРИМЕР 7: ОБРАТНЫЙ ОТСЧЕТ")
print(rasdelitel)

countdown = 5
print("  Запуск ракеты!")
while countdown > 0:
    print(f"  {countdown}...")
    countdown -= 1
print("  🚀 ПУСК!")


# ============================================================================
# ПРИМЕР 8: СЛОЖНОЕ УСЛОВИЕ
# ============================================================================
print("\n" + rasdelitel)
print("ПРИМЕР 8: ЦИКЛ СО СЛОЖНЫМ УСЛОВИЕМ")
print(rasdelitel)
print("Продолжаем ДО ТЕХ ПОР, пока выполняются ВСЕ условия")
print()

def process_with_complex_condition():
    """Демонстрация сложного условия"""
    value = 100
    iterations = 0
    max_iterations = 10
    
    print(f"  Начальное значение: {value}")
    print(f"  Максимум итераций: {max_iterations}")
    print()
    
    while value > 10 and iterations < max_iterations:
        print(f"    Итерация {iterations + 1}: value = {value}")
        value = int(value * 0.9)  # Уменьшаем на 10%
        iterations += 1
    
    print(f"\n  Причина выхода из цикла:")
    if value <= 10:
        print(f"    • Значение стало ≤ 10: {value}")
    if iterations >= max_iterations:
        print(f"    • Достигнут максимум итераций: {iterations}")
    
    return value

final_value = process_with_complex_condition()
print(f"\n  Финальное значение: {final_value}")


# ============================================================================
# ПРИМЕР 9: БЕСКОНЕЧНЫЙ ЦИКЛ С BREAK
# ============================================================================
print("\n" + rasdelitel)
print("ПРИМЕР 9: БЕСКОНЕЧНЫЙ ЦИКЛ С BREAK")
print(rasdelitel)
print("✓ ПАТТЕРН: while True + условие выхода")
print()

def menu_demo():
    """Демонстрация меню"""
    print("  --- МЕНЮ ---")
    print("  1. Опция 1")
    print("  2. Опция 2")
    print("  3. Выход")
    print()
    
    while True:
        choice = input("  Выберите пункт (введите число): ")
        
        if choice == '1':
            print("  → Вы выбрали опцию 1")
            break  # Выход из цикла
        elif choice == '2':
            print("  → Вы выбрали опцию 2")
            break
        elif choice == '3':
            print("  → До встречи!")
            break
        else:
            print("  ❌ Неверный выбор! Попробуйте еще раз.")

# Демонстрация (закомментировано):
# menu_demo()


# ============================================================================
# ПРИМЕР 10: СУММА ЧИСЕЛ ДО ОПРЕДЕЛЕННОЙ СУММЫ
# ============================================================================
print("\n" + rasdelitel)
print("ПРИМЕР 10: НАКОПЛЕНИЕ СУММЫ ДО ЦЕЛЕВОГО ЗНАЧЕНИЯ")
print(rasdelitel)

def sum_until_target(target):
    """Добавляем числа, пока сумма не достигнет target"""
    total = 0
    number = 1
    numbers_used = []
    
    while total < target:
        total += number
        numbers_used.append(number)
        number += 1
    
    return total, numbers_used

target_sum = 50
result_sum, numbers = sum_until_target(target_sum)
print(f"  Целевая сумма: {target_sum}")
print(f"  Использованные числа: {numbers}")
print(f"  Итоговая сумма: {result_sum}")


# ============================================================================
# ПРИМЕР 11: ОБРАБОТКА ПОКА СТРОКА НЕ ПУСТА
# ============================================================================
print("\n" + rasdelitel)
print("ПРИМЕР 11: УДАЛЕНИЕ ЭЛЕМЕНТОВ ИЗ СПИСКА")
print(rasdelitel)

def remove_even_numbers(lst):
    """Удалить все четные числа из списка"""
    index = 0
    removed_count = 0
    
    print(f"  Исходный список: {lst}")
    
    while index < len(lst):
        if lst[index] % 2 == 0:
            lst.pop(index)
            removed_count += 1
            # index НЕ увеличиваем, т.к. нужно проверить новый элемент
        else:
            index += 1
    
    print(f"  После удаления четных: {lst}")
    print(f"  Удалено элементов: {removed_count}")

numbers_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
remove_even_numbers(numbers_list)


# ============================================================================
# ПРИМЕР 12: ОПЕРАТОР ELSE В ЦИКЛЕ WHILE
# ============================================================================
print("\n" + rasdelitel)
print("ПРИМЕР 12: ОПЕРАТОР ELSE В ЦИКЛЕ WHILE")
print(rasdelitel)
print("✓ УНИКАЛЬНАЯ ОСОБЕННОСТЬ PYTHON!")
print()
print("СИНТАКСИС:")
print("  while условие:")
print("      # блок кода")
print("  else:")
print("      # выполняется, если цикл завершился ЕСТЕСТВЕННО (НЕ через break)")
print()
print("ВАЖНО:")
print("  • else выполняется, если условие while стало False")
print("  • else НЕ выполняется, если выход был через break")
print(rasdelitel)


# ┌────────────────────────────────────────────────────────────────────────┐
# │ ПРИМЕР 12.1: БАЗОВЫЙ ПРИМЕР - ЦИКЛ ЗАВЕРШИЛСЯ ЕСТЕСТВЕННО             │
# └────────────────────────────────────────────────────────────────────────┘
print("\n" + "─" * 80)
print("ПРИМЕР 12.1: Цикл завершился естественно (условие стало False)")
print("─" * 80)

count = 0
print(f"  Начальное значение: count = {count}")
print("  Цикл while count < 3:")

while count < 3:
    print(f"    Итерация: count = {count}")
    count += 1
else:
    # Блок else выполнится, так как цикл завершился когда count >= 3
    print(f"\n  ✓ Блок else выполнен!")
    print(f"  ✓ Цикл завершился естественно: count = {count} (условие стало False)")

print("\n  ОБЪЯСНЕНИЕ:")
print("    Цикл выполнился 3 раза (count: 0, 1, 2)")
print("    На 4-й проверке count = 3, условие count < 3 стало False")
print("    Поэтому блок else выполнился")


# ┌────────────────────────────────────────────────────────────────────────┐
# │ ПРИМЕР 12.2: ЦИКЛ ПРЕРВАН ЧЕРЕЗ BREAK - ELSE НЕ ВЫПОЛНЯЕТСЯ           │
# └────────────────────────────────────────────────────────────────────────┘
print("\n" + "─" * 80)
print("ПРИМЕР 12.2: Цикл прерван через break (else НЕ выполнится)")
print("─" * 80)

count = 0
target = 2
print(f"  Начальное значение: count = {count}, target = {target}")
print("  Цикл while count < 5 с break при count == target:")

while count < 5:
    print(f"    Итерация: count = {count}")
    if count == target:
        print(f"    → Найдено совпадение! count == {target}, выход через break")
        break
    count += 1
else:
    # Этот блок НЕ выполнится, так как был break
    print("  ✓ Блок else выполнен")

print("\n  ✓ Блок else НЕ выполнился (т.к. был break)")
print(f"  ✓ Финальное значение: count = {count}")

print("\n  ОБЪЯСНЕНИЕ:")
print("    Цикл был прерван через break на итерации count = 2")
print("    Поэтому блок else был пропущен")


# ┌────────────────────────────────────────────────────────────────────────┐
# │ ПРИМЕР 12.3: ПРАКТИЧЕСКОЕ ПРИМЕНЕНИЕ - ПОИСК ЭЛЕМЕНТА                 │
# └────────────────────────────────────────────────────────────────────────┘
print("\n" + "─" * 80)
print("ПРИМЕР 12.3: Практика - поиск элемента в списке")
print("─" * 80)
print("Используем else для определения: найден элемент или нет")
print()

def search_with_else(lst, target):
    """
    Поиск элемента с использованием while-else
    
    Преимущество: не нужна дополнительная переменная-флаг found = False
    """
    print(f"  Поиск {target} в списке {lst}")
    
    index = 0
    while index < len(lst):
        if lst[index] == target:
            print(f"  ✓ Элемент {target} найден на позиции {index}")
            break  # Прерываем цикл - else НЕ выполнится
        index += 1
    else:
        # Выполнится только если break не сработал (элемент не найден)
        print(f"  ✗ Элемент {target} НЕ найден в списке")
    
    print()

# Тесты:
numbers = [10, 20, 30, 40, 50]

# Случай 1: элемент найден
search_with_else(numbers, 30)

# Случай 2: элемент не найден
search_with_else(numbers, 99)

print("  СРАВНЕНИЕ С ТРАДИЦИОННЫМ ПОДХОДОМ:")
print("  ─" * 76)
print("  БЕЗ else (требуется флаг):")
print("    found = False")
print("    index = 0")
print("    while index < len(lst):")
print("        if lst[index] == target:")
print("            found = True")
print("            break")
print("        index += 1")
print("    if not found:")
print("        print('Не найдено')")
print()
print("  С else (чище и понятнее!):")
print("    index = 0")
print("    while index < len(lst):")
print("        if lst[index] == target:")
print("            break")
print("        index += 1")
print("    else:")
print("        print('Не найдено')")


# ┌────────────────────────────────────────────────────────────────────────┐
# │ ПРИМЕР 12.4: ВАЛИДАЦИЯ ВВОДА С ОГРАНИЧЕННЫМ ЧИСЛОМ ПОПЫТОК            │
# └────────────────────────────────────────────────────────────────────────┘
print("\n" + "─" * 80)
print("ПРИМЕР 12.4: Валидация с ограниченным числом попыток")
print("─" * 80)

def password_validator_demo(correct_password="secret123"):
    """
    Демонстрация валидации с максимальным числом попыток
    
    Используем else для различия:
    - Цикл завершился (попытки кончились) → блокировка
    - Был break (успешный ввод) → доступ разрешен
    """
    max_attempts = 3
    attempts = 0
    
    print(f"  Максимум попыток: {max_attempts}")
    print(f"  (Правильный пароль для теста: '{correct_password}')")
    print()
    
    while attempts < max_attempts:
        password = input(f"  Попытка {attempts + 1}/{max_attempts}. Введите пароль: ")
        
        if password == correct_password:
            print("  ✓ Пароль верный! Доступ разрешен.")
            break  # Успешная аутентификация → else не выполнится
        else:
            print("  ✗ Неверный пароль")
            attempts += 1
    else:
        # Выполнится только если все попытки исчерпаны (не было break)
        print(f"\n  ⚠️  Достигнуто максимальное количество попыток!")
        print("  ⚠️  Аккаунт временно заблокирован.")

# Демонстрация (закомментировано, требует ввода):
# password_validator_demo()


# ┌────────────────────────────────────────────────────────────────────────┐
# │ ПРИМЕР 12.5: ПРОВЕРКА ПРОСТОГО ЧИСЛА                                  │
# └────────────────────────────────────────────────────────────────────────┘
print("\n" + "─" * 80)
print("ПРИМЕР 12.5: Проверка, является ли число простым")
print("─" * 80)

def is_prime(n):
    """
    Проверка, является ли число простым
    
    Логика с while-else:
    - Если нашли делитель → break → else не выполнится → False
    - Если не нашли делителей → else выполнится → True
    """
    if n < 2:
        return False
    
    divisor = 2
    while divisor * divisor <= n:  # Проверяем до √n
        if n % divisor == 0:
            # Нашли делитель → число не простое
            return False
        divisor += 1
    else:
        # Цикл завершился естественно → делителей нет → число простое
        return True

# Тесты:
test_numbers = [1, 2, 3, 4, 5, 15, 17, 20, 23, 29, 30]

print(f"  Проверка чисел: {test_numbers}")
print()

for num in test_numbers:
    result = is_prime(num)
    status = "✓ ПРОСТОЕ" if result else "✗ НЕ простое"
    print(f"    {num:3d} → {status}")


# ┌────────────────────────────────────────────────────────────────────────┐
# │ ПРИМЕР 12.6: ОБРАБОТКА ОЧЕРЕДИ С УСЛОВИЕМ ОСТАНОВА                    │
# └────────────────────────────────────────────────────────────────────────┘
print("\n" + "─" * 80)
print("ПРИМЕР 12.6: Обработка очереди задач")
print("─" * 80)

def process_queue_demo():
    """
    Обработка очереди задач с возможностью экстренной остановки
    
    else показывает, что все задачи обработаны успешно
    break означает экстренную остановку
    """
    tasks = ["Задача 1", "Задача 2", "STOP", "Задача 4", "Задача 5"]
    index = 0
    
    print(f"  Очередь задач: {tasks}")
    print("  Обработка до команды STOP или конца очереди:")
    print()
    
    while index < len(tasks):
        task = tasks[index]
        
        if task == "STOP":
            print(f"    ⚠️  Получена команда STOP на позиции {index}")
            print("    → Экстренная остановка обработки")
            break
        
        print(f"    ✓ Обработана: {task}")
        index += 1
    else:
        # Выполнится только если очередь обработана полностью
        print(f"\n  ✓ Все {index} задач обработаны успешно!")
        print("  ✓ Очередь пуста")

process_queue_demo()


# ┌────────────────────────────────────────────────────────────────────────┐
# │ СРАВНИТЕЛЬНАЯ ТАБЛИЦА: С else vs БЕЗ else                              │
# └────────────────────────────────────────────────────────────────────────┘
print("\n" + "─" * 80)
print("СРАВНЕНИЕ: ТРАДИЦИОННЫЙ КОД vs КОД С while-else")
print("─" * 80)

print("\n🔴 БЕЗ else (требуется дополнительная переменная):")
print("─" * 80)
print("""
def find_negative(numbers):
    found = False              # Дополнительная переменная-флаг
    i = 0
    while i < len(numbers):
        if numbers[i] < 0:
            print(f"Найдено: {numbers[i]}")
            found = True
            break
        i += 1
    
    if not found:              # Проверка флага
        print("Отрицательных нет")
""")

print("\n🟢 С else (код чище и понятнее!):")
print("─" * 80)
print("""
def find_negative(numbers):
    i = 0
    while i < len(numbers):
        if numbers[i] < 0:
            print(f"Найдено: {numbers[i]}")
            break
        i += 1
    else:                      # Нет переменной-флага!
        print("Отрицательных нет")
""")


# ┌────────────────────────────────────────────────────────────────────────┐
# │ РЕЗЮМЕ: КОГДА ИСПОЛЬЗОВАТЬ while-else                                  │
# └────────────────────────────────────────────────────────────────────────┘
print("\n" + "─" * 80)
print("РЕЗЮМЕ: КОГДА ИСПОЛЬЗОВАТЬ while-else")
print("─" * 80)

print("\n✓ ИСПОЛЬЗУЙТЕ while-else, когда:")
print("  • Нужно различить \"нашли\" vs \"не нашли\"")
print("  • Есть условие досрочного выхода (break)")
print("  • Хотите избежать дополнительных переменных-флагов")
print("  • Нужно выполнить действие только при полном завершении цикла")

print("\n✗ НЕ ИСПОЛЬЗУЙТЕ while-else, если:")
print("  • В цикле нет break (else всегда выполнится → бессмысленно)")
print("  • Логика слишком сложная и else делает код запутанным")
print("  • Можно обойтись простым if после цикла")

print("\n📋 ТИПИЧНЫЕ СЦЕНАРИИ:")
print("  1. Поиск элемента в коллекции")
print("  2. Валидация с ограниченным числом попыток")
print("  3. Проверка условия для всех элементов")
print("  4. Обработка очереди/потока до специального маркера")
print("  5. Проверка математических свойств (простые числа и т.д.)")

print("\n⚡ ПРЕИМУЩЕСТВА:")
print("  • Меньше кода (не нужны флаги found/success)")
print("  • Более читаемо (явно показывает намерение)")
print("  • Меньше ошибок (нет забытых проверок флагов)")


# ============================================================================
# СРАВНЕНИЕ: FOR vs WHILE
# ============================================================================
print("\n" + rasdelitel)
print("СРАВНЕНИЕ: FOR vs WHILE")
print(rasdelitel)

print("\n✓ ИСПОЛЬЗУЙТЕ FOR, когда:")
print("  • Известно количество итераций")
print("  • Нужно перебрать коллекцию (список, строка, диапазон)")
print("  • Код более читаемый и безопасный")
print()
print("  Пример:")
print("    for i in range(5):")
print("        print(i)")

print("\n✓ ИСПОЛЬЗУЙТЕ WHILE, когда:")
print("  • Количество итераций заранее неизвестно")
print("  • Условие выхода сложное или динамическое")
print("  • Нужна валидация ввода")
print("  • Работаем с потоками данных (файлы, сеть, структуры)")
print()
print("  Пример:")
print("    while user_input != 'выход':")
print("        user_input = input('Команда: ')")


# ============================================================================
# ⚠️ ЧАСТЫЕ ОШИБКИ И КАК ИХ ИЗБЕЖАТЬ
# ============================================================================
print("\n" + rasdelitel)
print("⚠️  ЧАСТЫЕ ОШИБКИ")
print(rasdelitel)

print("\n❌ ОШИБКА 1: БЕСКОНЕЧНЫЙ ЦИКЛ - забыли выход")
print("─" * 80)
print("  Неправильно:")
print("    while True:")
print("        print('Привет')")
print("        # Нет условия выхода или break!")
print()
print("  Правильно:")
print("    while True:")
print("        response = input('Продолжить? (y/n): ')")
print("        if response.lower() == 'n':")
print("            break")

print("\n❌ ОШИБКА 2: ЗАБЫЛИ ОБНОВИТЬ ПЕРЕМЕННУЮ")
print("─" * 80)
print("  Неправильно:")
print("    i = 0")
print("    while i < 5:")
print("        print(i)")
print("        # Забыли i += 1 → бесконечный цикл!")
print()
print("  Правильно:")
print("    i = 0")
print("    while i < 5:")
print("        print(i)")
print("        i += 1")

print("\n❌ ОШИБКА 3: ИЗМЕНЕНИЕ СПИСКА ВО ВРЕМЯ ИТЕРАЦИИ")
print("─" * 80)
print("  Опасно:")
print("    items = [1, 2, 3, 4, 5]")
print("    i = 0")
print("    while i < len(items):")
print("        if items[i] % 2 == 0:")
print("            items.pop(i)  # Нарушаем итерацию!")
print("        i += 1")
print()
print("  Правильно:")
print("    items = [1, 2, 3, 4, 5]")
print("    i = 0")
print("    while i < len(items):")
print("        if items[i] % 2 == 0:")
print("            items.pop(i)")
print("            # i НЕ увеличиваем")
print("        else:")
print("            i += 1")
print()
print("  Или еще лучше:")
print("    items = [x for x in items if x % 2 != 0]")

print("\n❌ ОШИБКА 4: НЕПРАВИЛЬНАЯ ЛОГИКА УСЛОВИЯ")
print("─" * 80)
print("  Неправильно:")
print("    while x == 5:  # Выполняется только если x уже равен 5")
print("        x += 1")
print()
print("  Правильно:")
print("    while x != 5:")
print("        x += 1")


# ============================================================================
# ТАБЛИЦА РЕКОМЕНДАЦИЙ
# ============================================================================
print("\n" + rasdelitel)
print("ТАБЛИЦА: КОГДА ИСПОЛЬЗОВАТЬ WHILE")
print(rasdelitel)

table_data = [
    ("Известно N итераций", "for", "for i in range(10):"),
    ("Валидация ввода", "while", "while not valid:"),
    ("Чтение файла", "while", "while line := file.readline():"),
    ("Поиск в потоке", "while", "while not found:"),
    ("Обход связного списка", "while", "while node is not None:"),
    ("Игровой цикл", "while", "while game_running:"),
    ("Перебор списка", "for", "for item in items:"),
    ("Сложное условие", "while", "while a > 0 and b < 100:"),
]

print("\n{:<25} {:<10} {:<40}".format("СИТУАЦИЯ", "ВЫБОР", "ПРИМЕР"))
print("─" * 75)
for situation, choice, example in table_data:
    print("{:<25} {:<10} {:<40}".format(situation, choice, example))


print("\n" + rasdelitel)
print("КОНЕЦ РУКОВОДСТВА ПО ЦИКЛУ WHILE")
print(rasdelitel)
