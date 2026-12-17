"""
МЕТОДЫ РАБОТЫ СО СПИСКАМИ (LIST) В PYTHON

Списки - это изменяемые упорядоченные коллекции, которые могут содержать
элементы любых типов данных.

ОСНОВНЫЕ МЕТОДЫ:
1. append(x)      - добавить элемент в конец
2. extend(iter)   - расширить список элементами из итерируемого объекта
3. insert(i, x)   - вставить элемент на позицию i
4. remove(x)      - удалить первое вхождение элемента x
5. pop([i])       - удалить и вернуть элемент по индексу (по умолчанию последний)
6. clear()        - очистить список
7. index(x)       - найти индекс первого вхождения элемента x
8. count(x)       - подсчитать количество вхождений x
9. sort()         - отсортировать список на месте
10. reverse()     - развернуть список
11. copy()        - создать поверхностную копию

ВАЖНО: Большинство методов изменяют список НА МЕСТЕ и возвращают None!
"""

rasdelitel = "─" * 70

# ============================================================================
# ЧАСТЬ 1: МЕТОДЫ ДОБАВЛЕНИЯ ЭЛЕМЕНТОВ
# ============================================================================

print(rasdelitel)
print("ЧАСТЬ 1: МЕТОДЫ ДОБАВЛЕНИЯ ЭЛЕМЕНТОВ")
print(rasdelitel)
print()

# --- Метод append() - добавление элемента в конец списка ---

print("1. МЕТОД append(x) - добавить элемент в конец")
print(rasdelitel)

# Создаем список
fruits = ['яблоко', 'банан', 'апельсин']
print(f"Исходный список: {fruits}")

# Добавляем один элемент
fruits.append('киви')
print(f"После append('киви'): {fruits}")

# append() всегда добавляет ОДИН элемент, даже если это список
fruits.append(['манго', 'ананас'])
print(f"После append(['манго', 'ананас']): {fruits}")
print("  => Список добавился как ОДИН вложенный элемент!")
print()

# append() возвращает None
result = fruits.append('груша')
print(f"Возвращаемое значение append(): {result}")
print(f"Список после append('груша'): {fruits}")
print()

# Типичная ошибка: lst = lst.append(x) - список станет None!
print("ОШИБКА: НЕ делайте так:")
wrong_list = [1, 2, 3]
wrong_list = wrong_list.append(4)  # wrong_list теперь None!
print(f"wrong_list = wrong_list.append(4) => {wrong_list}")
print()

# --- Метод extend() - расширение списка ---

print("2. МЕТОД extend(iterable) - расширить список")
print(rasdelitel)

numbers = [1, 2, 3]
print(f"Исходный список: {numbers}")

# Расширяем списком
numbers.extend([4, 5, 6])
print(f"После extend([4, 5, 6]): {numbers}")

# Расширяем кортежем
numbers.extend((7, 8))
print(f"После extend((7, 8)): {numbers}")

# Расширяем строкой (каждый символ - отдельный элемент)
letters = ['a', 'b']
letters.extend('cd')
print(f"letters.extend('cd'): {letters}")
print("  => Каждый символ строки стал отдельным элементом")
print()

# Сравнение append() и extend()
print("РАЗНИЦА между append() и extend():")
list1 = [1, 2]
list2 = [1, 2]

list1.append([3, 4])
list2.extend([3, 4])

print(f"list1.append([3, 4]):  {list1}  <= вложенный список")
print(f"list2.extend([3, 4]):  {list2}  <= отдельные элементы")
print()

# Альтернатива extend() - оператор +=
list3 = [1, 2, 3]
list3 += [4, 5, 6]  # Эквивалентно list3.extend([4, 5, 6])
print(f"Использование +=: {list3}")
print()

# --- Метод insert() - вставка элемента по индексу ---

print("3. МЕТОД insert(index, x) - вставить элемент по индексу")
print(rasdelitel)

colors = ['красный', 'синий', 'зеленый']
print(f"Исходный список: {colors}")

# Вставка в середину
colors.insert(1, 'желтый')
print(f"После insert(1, 'желтый'): {colors}")

# Вставка в начало
colors.insert(0, 'черный')
print(f"После insert(0, 'черный'): {colors}")

# Вставка в конец (индекс больше длины)
colors.insert(100, 'белый')
print(f"После insert(100, 'белый'): {colors}")
print("  => Индекс больше длины - вставка в конец")
print()

# Отрицательные индексы
numbers = [1, 2, 3, 4, 5]
numbers.insert(-1, 99)  # Вставка ПЕРЕД последним элементом
print(f"numbers.insert(-1, 99): {numbers}")
print("  => Элемент вставлен перед последним")
print()

# Производительность: insert() в начало списка - медленная операция O(n)
print("ВАЖНО: insert(0, x) медленнее, чем append(x)")
print("  Для частых вставок в начало используйте collections.deque")
print()

# ============================================================================
# ЧАСТЬ 2: МЕТОДЫ УДАЛЕНИЯ ЭЛЕМЕНТОВ
# ============================================================================

print(rasdelitel)
print("ЧАСТЬ 2: МЕТОДЫ УДАЛЕНИЯ ЭЛЕМЕНТОВ")
print(rasdelitel)
print()

# --- Метод remove() - удаление первого вхождения ---

print("4. МЕТОД remove(x) - удалить первое вхождение элемента")
print(rasdelitel)

animals = ['кот', 'собака', 'кот', 'птица', 'кот']
print(f"Исходный список: {animals}")

# Удаляем первое вхождение 'кот'
animals.remove('кот')
print(f"После remove('кот'): {animals}")
print("  => Удален только ПЕРВЫЙ 'кот'")
print()

# Попытка удалить несуществующий элемент вызывает ValueError
print("Попытка удалить несуществующий элемент:")
try:
    animals.remove('слон')
    print("Элемент удален")
except ValueError as e:
    print(f"ОШИБКА: {e}")
print()

# Безопасное удаление с проверкой
print("Безопасное удаление:")
value_to_remove = 'мышь'
if value_to_remove in animals:
    animals.remove(value_to_remove)
    print(f"Элемент '{value_to_remove}' удален")
else:
    print(f"Элемент '{value_to_remove}' не найден в списке")
print()

# Удаление всех вхождений элемента
print("Удаление ВСЕХ вхождений элемента:")
numbers = [1, 2, 3, 2, 4, 2, 5]
print(f"Исходный список: {numbers}")

value = 2
while value in numbers:
    numbers.remove(value)

print(f"После удаления всех {value}: {numbers}")
print()

# --- Метод pop() - удаление с возвратом значения ---

print("5. МЕТОД pop([index]) - удалить и вернуть элемент")
print(rasdelitel)

stack = [10, 20, 30, 40, 50]
print(f"Исходный список: {stack}")

# Удаление последнего элемента (по умолчанию)
last = stack.pop()
print(f"pop() вернул: {last}")
print(f"Список после pop(): {stack}")
print()

# Удаление по конкретному индексу
second = stack.pop(1)
print(f"pop(1) вернул: {second}")
print(f"Список после pop(1): {stack}")
print()

# Использование pop() для реализации стека (LIFO - Last In First Out)
print("Использование как СТЕК (LIFO):")
stack_demo = []
stack_demo.append('первый')
stack_demo.append('второй')
stack_demo.append('третий')
print(f"Стек: {stack_demo}")
print(f"Извлекаем: {stack_demo.pop()}")  # третий
print(f"Извлекаем: {stack_demo.pop()}")  # второй
print(f"Остался: {stack_demo}")
print()

# Использование pop(0) для реализации очереди (FIFO - First In First Out)
print("Использование как ОЧЕРЕДЬ (FIFO):")
queue = ['первый', 'второй', 'третий']
print(f"Очередь: {queue}")
print(f"Обслуживаем: {queue.pop(0)}")  # первый
print(f"Обслуживаем: {queue.pop(0)}")  # второй
print(f"Остался: {queue}")
print("  ПРИМЕЧАНИЕ: pop(0) медленный! Для очередей используйте deque")
print()

# Попытка pop() из пустого списка вызывает IndexError
print("pop() из пустого списка:")
empty = []
try:
    empty.pop()
except IndexError as e:
    print(f"ОШИБКА: {e}")
print()

# --- Метод clear() - полная очистка списка ---

print("6. МЕТОД clear() - очистить весь список")
print(rasdelitel)

data = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print(f"Исходный список: {data}")

data.clear()
print(f"После clear(): {data}")
print(f"Длина списка: {len(data)}")
print()

# Альтернативные способы очистки
print("Альтернативные способы очистки:")
alt1 = [1, 2, 3]
alt2 = [1, 2, 3]
alt3 = [1, 2, 3]

alt1.clear()       # Метод clear()
alt2[:] = []       # Присвоение пустого списка через срез
alt3 = []          # Создание нового пустого списка

print(f"clear():    {alt1}")
print(f"[:] = []:   {alt2}")
print(f"= []:       {alt3}")
print()
print("РАЗНИЦА: clear() и [:]=[] изменяют существующий список,")
print("         =[] создает новый список (старый может остаться в памяти)")
print()

# ============================================================================
# ЧАСТЬ 3: МЕТОДЫ ПОИСКА И ПОДСЧЕТА
# ============================================================================

print(rasdelitel)
print("ЧАСТЬ 3: МЕТОДЫ ПОИСКА И ПОДСЧЕТА")
print(rasdelitel)
print()

# --- Метод index() - поиск индекса элемента ---

print("7. МЕТОД index(x, [start, [end]]) - найти индекс элемента")
print(rasdelitel)

fruits = ['яблоко', 'банан', 'апельсин', 'банан', 'киви', 'банан']
print(f"Список: {fruits}")

# Поиск первого вхождения
idx = fruits.index('банан')
print(f"index('банан') = {idx}")
print("  => Индекс ПЕРВОГО вхождения")
print()

# Поиск с указанием начальной позиции
idx2 = fruits.index('банан', 2)
print(f"index('банан', 2) = {idx2}")
print("  => Первое вхождение начиная с индекса 2")
print()

# Поиск в диапазоне [start:end)
idx3 = fruits.index('апельсин', 0, 5)
print(f"index('апельсин', 0, 5) = {idx3}")
print("  => Поиск в диапазоне [0:5)")
print()

# Поиск несуществующего элемента вызывает ValueError
print("Поиск несуществующего элемента:")
try:
    fruits.index('манго')
except ValueError as e:
    print(f"ОШИБКА: {e}")
print()

# Безопасный поиск
print("Безопасный поиск:")
search_item = 'груша'
if search_item in fruits:
    idx = fruits.index(search_item)
    print(f"'{search_item}' найден на позиции {idx}")
else:
    print(f"'{search_item}' не найден в списке")
print()

# Поиск всех индексов элемента
print("Найти ВСЕ индексы элемента:")
target = 'банан'
all_indices = [i for i, x in enumerate(fruits) if x == target]
print(f"Все индексы '{target}': {all_indices}")
print()

# --- Метод count() - подсчет вхождений ---

print("8. МЕТОД count(x) - подсчитать количество вхождений")
print(rasdelitel)

numbers = [1, 2, 3, 2, 4, 2, 5, 2, 6]
print(f"Список: {numbers}")

count_2 = numbers.count(2)
print(f"count(2) = {count_2}")
print("  => Число 2 встречается 4 раза")
print()

# Подсчет несуществующего элемента возвращает 0
count_99 = numbers.count(99)
print(f"count(99) = {count_99}")
print("  => Элемент не найден, возвращается 0")
print()

# Подсчет в списке строк
words = ['python', 'java', 'python', 'c++', 'python', 'javascript']
print(f"\nСписок слов: {words}")
for word in set(words):
    count = words.count(word)
    print(f"  '{word}': {count} раз(а)")
print()

# Подсчет вложенных структур
print("Подсчет вложенных списков:")
lists = [[1, 2], [3, 4], [1, 2], [5, 6], [1, 2]]
target = [1, 2]
count = lists.count(target)
print(f"Список: {lists}")
print(f"count([1, 2]) = {count}")
print()

# Практическое применение: проверка на дубликаты
print("Проверка наличия дубликатов в списке:")
test_list = [1, 2, 3, 4, 5]
has_duplicates = any(test_list.count(x) > 1 for x in test_list)
print(f"Список: {test_list}")
print(f"Есть дубликаты? {has_duplicates}")

test_list2 = [1, 2, 3, 2, 4]
has_duplicates2 = any(test_list2.count(x) > 1 for x in test_list2)
print(f"Список: {test_list2}")
print(f"Есть дубликаты? {has_duplicates2}")
print()

# Поиск самого частого элемента
print("Поиск самого частого элемента:")
items = ['a', 'b', 'a', 'c', 'a', 'b', 'd', 'a']
print(f"Список: {items}")
most_common = max(set(items), key=items.count)
print(f"Самый частый элемент: '{most_common}' ({items.count(most_common)} раз)")
print()

# ============================================================================
# ЧАСТЬ 4: МЕТОДЫ СОРТИРОВКИ И ИЗМЕНЕНИЯ ПОРЯДКА
# ============================================================================

print(rasdelitel)
print("ЧАСТЬ 4: МЕТОДЫ СОРТИРОВКИ И ИЗМЕНЕНИЯ ПОРЯДКА")
print(rasdelitel)
print()

# --- Метод sort() - сортировка на месте ---

print("9. МЕТОД sort(*, key=None, reverse=False) - сортировка на месте")
print(rasdelitel)

# Простая сортировка чисел
numbers = [5, 2, 8, 1, 9, 3]
print(f"Исходный список: {numbers}")
numbers.sort()
print(f"После sort(): {numbers}")
print("  => Отсортирован по возрастанию")
print()

# Сортировка в обратном порядке
numbers = [5, 2, 8, 1, 9, 3]
numbers.sort(reverse=True)
print(f"sort(reverse=True): {numbers}")
print("  => Отсортирован по убыванию")
print()

# Сортировка строк
print("Сортировка строк:")
words = ['яблоко', 'Банан', 'апельсин', 'Ананас']
print(f"Исходный список: {words}")
words_copy = words.copy()
words_copy.sort()
print(f"После sort(): {words_copy}")
print("  => Заглавные буквы идут ПЕРЕД строчными (по ASCII/Unicode)")
print()

# Сортировка без учета регистра
words_lower = words.copy()
words_lower.sort(key=str.lower)
print(f"sort(key=str.lower): {words_lower}")
print("  => Сортировка без учета регистра")
print()

# Сортировка по длине строки
print("Сортировка по длине строки:")
languages = ['Python', 'JavaScript', 'C', 'Java', 'Go', 'Ruby']
print(f"Исходный список: {languages}")
languages.sort(key=len)
print(f"sort(key=len): {languages}")
print("  => Отсортировано по длине названия")
print()

# Сортировка по длине, затем по алфавиту
languages2 = ['Python', 'C', 'Java', 'Go', 'Ruby', 'Rust']
languages2.sort(key=lambda x: (len(x), x.lower()))
print(f"sort(key=lambda x: (len(x), x.lower())): {languages2}")
print("  => Сначала по длине, потом по алфавиту")
print()

# Сортировка списка кортежей
print("Сортировка списка кортежей:")
students = [
    ('Иван', 85, 20),
    ('Мария', 92, 19),
    ('Петр', 78, 21),
    ('Анна', 95, 19)
]
print("Исходный список:")
for s in students:
    print(f"  {s}")

# По оценке (второй элемент)
students_by_grade = students.copy()
students_by_grade.sort(key=lambda x: x[1], reverse=True)
print("\nОтсортировано по оценке (по убыванию):")
for s in students_by_grade:
    print(f"  {s[0]}: {s[1]} баллов")
print()

# По возрасту, затем по имени
students_by_age = students.copy()
students_by_age.sort(key=lambda x: (x[2], x[0]))
print("Отсортировано по возрасту, затем по имени:")
for s in students_by_age:
    print(f"  {s[0]}, {s[2]} лет: {s[1]} баллов")
print()

# ВАЖНО: sort() возвращает None!
print("ВАЖНО: sort() возвращает None!")
test = [3, 1, 2]
result = test.sort()
print(f"result = test.sort() => {result}")
print(f"test = {test}")
print()

# Разница между sort() и sorted()
print("РАЗНИЦА: sort() vs sorted()")
original = [5, 2, 8, 1, 9]
print(f"Исходный список: {original}")

# sort() изменяет список на месте
list1 = original.copy()
list1.sort()
print(f"list1.sort(): list1 = {list1}")

# sorted() создает НОВЫЙ отсортированный список
list2 = original.copy()
sorted_list2 = sorted(list2)
print(f"sorted(list2): list2 = {list2}, sorted_list2 = {sorted_list2}")
print()

# --- Метод reverse() - разворот списка ---

print("10. МЕТОД reverse() - развернуть список")
print(rasdelitel)

numbers = [1, 2, 3, 4, 5]
print(f"Исходный список: {numbers}")
numbers.reverse()
print(f"После reverse(): {numbers}")
print("  => Порядок элементов изменен на обратный")
print()

# reverse() работает с любыми типами
mixed = ['a', 1, 'b', 2, 'c', 3]
print(f"Смешанный список: {mixed}")
mixed.reverse()
print(f"После reverse(): {mixed}")
print()

# ВАЖНО: reverse() возвращает None!
test = [1, 2, 3]
result = test.reverse()
print(f"result = test.reverse() => {result}")
print(f"test = {test}")
print()

# Способы разворота списка
print("Три способа развернуть список:")
original = [1, 2, 3, 4, 5]

# Способ 1: метод reverse() - изменяет на месте
list1 = original.copy()
list1.reverse()
print(f"1. list.reverse():     {list1} (изменяет оригинал)")

# Способ 2: функция reversed() - возвращает итератор
list2 = original.copy()
reversed_iter = reversed(list2)
list2_reversed = list(reversed_iter)
print(f"2. reversed(list):     {list2_reversed} (оригинал: {list2})")

# Способ 3: срез [::-1] - создает новый список
list3 = original.copy()
list3_reversed = list3[::-1]
print(f"3. list[::-1]:         {list3_reversed} (оригинал: {list3})")
print()

# ============================================================================
# ЧАСТЬ 5: МЕТОД КОПИРОВАНИЯ
# ============================================================================

print(rasdelitel)
print("ЧАСТЬ 5: МЕТОД КОПИРОВАНИЯ")
print(rasdelitel)
print()

# --- Метод copy() - создание копии ---

print("11. МЕТОД copy() - создать поверхностную копию")
print(rasdelitel)

# Простое копирование
original = [1, 2, 3, 4, 5]
print(f"Исходный список: {original}")

copy_list = original.copy()
copy_list[0] = 999

print(f"После изменения копии:")
print(f"  Оригинал: {original}")
print(f"  Копия:    {copy_list}")
print("  => Оригинал НЕ изменился!")
print()

# Разница между копированием и присваиванием
print("РАЗНИЦА: копирование vs присваивание")
original = [1, 2, 3, 4, 5]
print(f"Исходный список: {original}")

# Копирование - создается новый список
copy1 = original.copy()
copy1[0] = 111
print(f"\nПосле copy1 = original.copy() и copy1[0] = 111:")
print(f"  original: {original}  (НЕ изменился)")
print(f"  copy1:    {copy1}")

# Присваивание - создается ссылка на тот же список
reference = original
reference[0] = 777
print(f"\nПосле reference = original и reference[0] = 777:")
print(f"  original:  {original}  (ИЗМЕНИЛСЯ!)")
print(f"  reference: {reference}")
print(f"  Это ОДИН И ТОТ ЖЕ список!")
print()

# Проверка идентичности
print("Проверка идентичности объектов:")
a = [1, 2, 3]
b = a.copy()  # Копия
c = a         # Ссылка

print(f"a = [1, 2, 3]")
print(f"b = a.copy()")
print(f"c = a")
print(f"\na is b: {a is b}  (разные объекты)")
print(f"a is c: {a is c}  (один и тот же объект)")
print(f"a == b: {a == b}  (содержимое одинаковое)")
print()

# Поверхностное копирование (shallow copy)
print("ВАЖНО: copy() создает ПОВЕРХНОСТНУЮ копию!")
original = [[1, 2], [3, 4], [5, 6]]
print(f"Список списков: {original}")

shallow = original.copy()
shallow[0][0] = 999  # Изменяем вложенный список

print(f"\nПосле shallow[0][0] = 999:")
print(f"  original: {original}  (ИЗМЕНИЛСЯ!)")
print(f"  shallow:  {shallow}")
print("  => Вложенные списки не копируются, копируются только ссылки!")
print()

# Глубокое копирование (deep copy)
print("Для вложенных структур используйте deepcopy:")
import copy as copy_module

original = [[1, 2], [3, 4], [5, 6]]
print(f"Список списков: {original}")

deep = copy_module.deepcopy(original)
deep[0][0] = 999

print(f"\nПосле deep[0][0] = 999:")
print(f"  original: {original}  (НЕ изменился)")
print(f"  deep:     {deep}")
print("  => deepcopy() рекурсивно копирует все вложенные объекты")
print()

# Способы копирования списка
print("Три способа скопировать список:")
original = [1, 2, 3, 4, 5]

copy1 = original.copy()           # Метод copy()
copy2 = list(original)             # Конструктор list()
copy3 = original[:]                # Срез

print(f"original.copy():  {copy1}")
print(f"list(original):   {copy2}")
print(f"original[:]:      {copy3}")
print("\nВсе три способа создают поверхностную копию")
print()

# ============================================================================
# ЧАСТЬ 6: ПРАКТИЧЕСКИЕ ПРИМЕРЫ
# ============================================================================

print(rasdelitel)
print("ЧАСТЬ 6: ПРАКТИЧЕСКИЕ ПРИМЕРЫ")
print(rasdelitel)
print()

# --- Пример 1: Управление списком задач ---

print("ПРИМЕР 1: Список задач (To-Do List)")
print(rasdelitel)

tasks = []

# Добавление задач
tasks.append("Купить продукты")
tasks.append("Сделать уроки")
tasks.append("Позвонить маме")
tasks.insert(0, "Проснуться")  # Самая важная задача - в начало!

print("Список задач:")
for i, task in enumerate(tasks, 1):
    print(f"  {i}. {task}")
print()

# Выполнение задачи
completed = tasks.pop(0)
print(f"Выполнено: [V] {completed}")
print(f"Осталось задач: {len(tasks)}")
print()

# Удаление задачи
if "Сделать уроки" in tasks:
    tasks.remove("Сделать уроки")
    print("Задача 'Сделать уроки' удалена из списка")
print()

print("Оставшиеся задачи:")
for i, task in enumerate(tasks, 1):
    print(f"  {i}. {task}")
print()

# --- Пример 2: Работа со списком покупок ---

print("ПРИМЕР 2: Список покупок")
print(rasdelitel)

shopping_list = []

# Добавление товаров
items_to_add = ["хлеб", "молоко", "яйца", "сыр", "масло"]
shopping_list.extend(items_to_add)
print(f"Добавлено товаров: {len(items_to_add)}")
print(f"Список покупок: {shopping_list}")
print()

# Проверка наличия товара
item = "молоко"
if item in shopping_list:
    print(f"'{item}' есть в списке на позиции {shopping_list.index(item)}")
print()

# Сортировка по алфавиту
shopping_list.sort()
print(f"Отсортированный список: {shopping_list}")
print()

# Покупка товара
bought = shopping_list.pop(0)
print(f"Купили: {bought}")
print(f"Осталось купить: {shopping_list}")
print()

# --- Пример 3: Статистика оценок ---

print("ПРИМЕР 3: Статистика оценок студента")
print(rasdelitel)

grades = [85, 92, 78, 95, 88, 76, 90, 94, 89, 87]
print(f"Оценки: {grades}")
print()

# Статистика
print("Статистика:")
print(f"  Количество оценок: {len(grades)}")
print(f"  Минимальная оценка: {min(grades)}")
print(f"  Максимальная оценка: {max(grades)}")
print(f"  Средняя оценка: {sum(grades) / len(grades):.2f}")
print()

# Сортировка
sorted_grades = grades.copy()
sorted_grades.sort(reverse=True)
print(f"Оценки по убыванию: {sorted_grades}")
print()

# Топ-3 оценки
top3 = sorted_grades[:3]
print(f"Топ-3 оценки: {top3}")
print()

# Подсчет конкретной оценки
target_grade = 90
count = grades.count(target_grade)
print(f"Оценку {target_grade} студент получил {count} раз(а)")
print()

# --- Пример 4: Обработка данных ---

print("ПРИМЕР 4: Удаление дубликатов")
print(rasdelitel)

data = [1, 2, 3, 2, 4, 1, 5, 3, 6, 4, 7]
print(f"Исходные данные: {data}")
print(f"Длина: {len(data)}")
print()

# Удаление дубликатов с сохранением порядка
unique_data = []
for item in data:
    if item not in unique_data:
        unique_data.append(item)

print(f"Уникальные данные: {unique_data}")
print(f"Длина: {len(unique_data)}")
print(f"Удалено дубликатов: {len(data) - len(unique_data)}")
print()

# Альтернатива через dict (Python 3.7+)
unique_data2 = list(dict.fromkeys(data))
print(f"Через dict.fromkeys(): {unique_data2}")
print()

# --- Пример 5: Стек (Stack) ---

print("ПРИМЕР 5: Реализация стека (LIFO)")
print(rasdelitel)

print("Стек - структура данных 'Last In, First Out'")
print()

stack = []

# Добавление элементов (push)
print("Операция PUSH (добавление):")
for item in [1, 2, 3, 4, 5]:
    stack.append(item)
    print(f"  Push {item}: stack = {stack}")
print()

# Извлечение элементов (pop)
print("Операция POP (извлечение):")
while stack:
    item = stack.pop()
    print(f"  Pop {item}: stack = {stack}")
print()

# --- Пример 6: Очередь (Queue) ---

print("ПРИМЕР 6: Реализация очереди (FIFO)")
print(rasdelitel)

print("Очередь - структура данных 'First In, First Out'")
print("ПРИМЕЧАНИЕ: Для реальных задач используйте collections.deque")
print()

queue = []

# Добавление элементов
print("Добавление в очередь:")
for item in ['A', 'B', 'C', 'D']:
    queue.append(item)
    print(f"  Добавлен {item}: queue = {queue}")
print()

# Обслуживание очереди
print("Обслуживание очереди:")
while queue:
    item = queue.pop(0)
    print(f"  Обслужен {item}: queue = {queue}")
print()

# --- Пример 7: Фильтрация списка ---

print("ПРИМЕР 7: Фильтрация и обработка")
print(rasdelitel)

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print(f"Исходные числа: {numbers}")
print()

# Оставить только четные числа
even_numbers = []
for num in numbers:
    if num % 2 == 0:
        even_numbers.append(num)

print(f"Четные числа: {even_numbers}")
print()

# Удалить все четные числа из оригинального списка
print("Удаление четных чисел:")
numbers_copy = numbers.copy()
for num in even_numbers:
    if num in numbers_copy:
        numbers_copy.remove(num)

print(f"После удаления четных: {numbers_copy}")
print()

# ============================================================================
# ЧАСТЬ 7: ЦЕПОЧКИ МЕТОДОВ И КОМБИНАЦИИ
# ============================================================================

print(rasdelitel)
print("ЧАСТЬ 7: ВАЖНЫЕ ОСОБЕННОСТИ")
print(rasdelitel)
print()

# Методы, изменяющие список, возвращают None
print("1. Методы, изменяющие список, возвращают None:")
print(rasdelitel)

test_list = [3, 1, 2]
print(f"Исходный список: {test_list}")
print()

methods_return_none = [
    "append(x)",
    "extend(iter)",
    "insert(i, x)",
    "remove(x)",
    "clear()",
    "sort()",
    "reverse()"
]

print("Методы, возвращающие None:")
for method in methods_return_none:
    print(f"  - {method}")
print()

print("Методы, возвращающие значение:")
print("  - pop([i])  => возвращает удаленный элемент")
print("  - copy()    => возвращает копию списка")
print("  - index(x)  => возвращает индекс")
print("  - count(x)  => возвращает количество")
print()

# Типичная ошибка
print("ТИПИЧНАЯ ОШИБКА:")
wrong = [3, 1, 2]
wrong = wrong.sort()  # wrong станет None!
print(f"lst = lst.sort() => {wrong}")
print("  НИКОГДА не присваивайте результат методов, возвращающих None!")
print()

# Сравнение методов списка и встроенных функций
print("2. Методы списка vs встроенные функции:")
print(rasdelitel)

original = [5, 2, 8, 1, 9]
print(f"Исходный список: {original}")
print()

# sort() vs sorted()
list1 = original.copy()
list1.sort()  # Изменяет на месте, возвращает None
print(f"list.sort():      {list1} (изменяет оригинал)")

list2 = original.copy()
sorted_list2 = sorted(list2)  # Создает новый список
print(f"sorted(list):     {sorted_list2} (оригинал: {list2})")
print()

# reverse() vs reversed()
list3 = original.copy()
list3.reverse()  # Изменяет на месте, возвращает None
print(f"list.reverse():   {list3} (изменяет оригинал)")

list4 = original.copy()
reversed_list4 = list(reversed(list4))  # Возвращает итератор
print(f"reversed(list):   {reversed_list4} (оригинал: {list4})")
print()

# ============================================================================
# ИТОГОВАЯ ТАБЛИЦА
# ============================================================================

print(rasdelitel)
print("ИТОГОВАЯ ТАБЛИЦА МЕТОДОВ")
print(rasdelitel)
print()

summary = """
┌─────────────────────┬──────────────────────────┬─────────────┬──────────────┐
│ Метод               │ Описание                 │ Изменяет?   │ Возвращает   │
├─────────────────────┼──────────────────────────┼─────────────┼──────────────┤
│ append(x)           │ Добавить в конец         │ Да          │ None         │
│ extend(iterable)    │ Расширить список         │ Да          │ None         │
│ insert(i, x)        │ Вставить по индексу      │ Да          │ None         │
│ remove(x)           │ Удалить первое вхождение │ Да          │ None         │
│ pop([i])            │ Удалить и вернуть        │ Да          │ Элемент      │
│ clear()             │ Очистить список          │ Да          │ None         │
│ index(x[,start,end])│ Найти индекс             │ Нет         │ Индекс (int) │
│ count(x)            │ Подсчитать вхождения     │ Нет         │ Число (int)  │
│ sort([key,reverse]) │ Сортировать на месте     │ Да          │ None         │
│ reverse()           │ Развернуть список        │ Да          │ None         │
│ copy()              │ Копировать список        │ Нет         │ Новый список │
└─────────────────────┴──────────────────────────┴─────────────┴──────────────┘

СЛОЖНОСТЬ ОПЕРАЦИЙ (Big O):
- append(x)       : O(1) - константное время
- extend(iter)    : O(k) - где k = len(iter)
- insert(i, x)    : O(n) - нужно сдвинуть элементы
- remove(x)       : O(n) - поиск + сдвиг
- pop()           : O(1) - удаление с конца
- pop(0)          : O(n) - удаление с начала
- clear()         : O(n)
- index(x)        : O(n) - линейный поиск
- count(x)        : O(n) - нужно проверить все элементы
- sort()          : O(n log n) - алгоритм Timsort
- reverse()       : O(n)
- copy()          : O(n)
- in operator     : O(n) - линейный поиск
- len()           : O(1) - хранится размер
"""

print(summary)

print(rasdelitel)
print("КОНЕЦ ПРИМЕРОВ")
print(rasdelitel)
