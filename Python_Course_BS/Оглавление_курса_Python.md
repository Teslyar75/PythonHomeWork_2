# 📚 Учебник Python: Оглавление курса

Добро пожаловать в структурированный учебник по программированию на Python! 
Материалы здесь расположены по мере усложнения: от базовых концепций и типов данных до функций и объектно-ориентированного программирования. По мере прохождения тем, отмечайте изученное прогрессом.

Этот документ будет пополняться новыми темами. 🚀

### Папки с кодом, задачами и решениями (порядок изучения)

Учебные `.py` разложены по темам в каталогах `01_…`–`19_…`. В каждой тематической папке часто есть **`TASKS.md`** и **`solutions.py`**; отдельные справочные файлы могут идти без задач.

| Папка | Тема |
|-------|------|
| `01_numbers` | Числа |
| `02_strings` | Строки |
| `03_lists` | Списки |
| `04_tuples` | Кортежи |
| `05_sets` | Множества |
| `06_dicts` | Словари |
| `07_range` | `range` |
| `08_built_in_functions` | Встроенные функции |
| `09_logical_operators` | Логика |
| `10_zip` | `zip` |
| `11_unpacking` | Распаковка `*` / `**` |
| `12_errors` | Исключения |
| `13_lambda` | Lambda |
| `14_closures` | Замыкания |
| `15_magic_methods` | Магические методы |
| `16_pep8_style` | PEP 8 |
| `17_conditionals` | Условия: `if` / `elif` / `else`, тернарный оператор |
| `18_ternary_operator` | Тернарный оператор: отдельный конспект и примеры |
| `19_loops` | Циклы: `for`, `while`, `range`, `break`, `continue`, `else` |
| `20_generators` | Генераторы: iterator, `yield`, generator expression |
| `21_classes` | Классы и объекты: `class`, `__init__`, `self`, методы |
| `22_class_methods` | Методы класса: декоратор `@classmethod`, `cls` |

---

## 🟢 Модуль 1. Введение и базовые концепции
Здесь мы знакомимся с языком, его особенностями по сравнению с другими языками, а также изучаем правила написания чистого кода.

* 📄 [Python по сравнению с другими языками (Сравнение)](python_vs_other_languages.md)
* 📄 [Python для опытных программистов (Основы синтаксиса)](Python_For_Experienced_Programmers.md)
* 🐍 [Стандарт оформления кода (PEP 8)](16_pep8_style/pep8.py)

---

## 🟡 Модуль 2. Типы данных
Знакомство с простыми типами данных (числа, строки) и их методами.

* 📄 [Сравнительный гайд по типам данных (Общий обзор)](Data_Types_Comparison_Guide.md)
* 🐍 [Методы для работы с числами (int, float)](01_numbers/methods_for_numbers.py)
* 🐍 [Методы для работы со строками (str)](02_strings/methods_for_string.py)

---

## 🟠 Модуль 3. Структуры данных (Коллекции)
Изучение более сложных структур данных, которые позволяют хранить множество элементов множеством разных способов.

* 🐍 [Списки (list) и их методы](03_lists/methods_for_lists.py)
* 🐍 [Кортежи (tuple) и их особенности](04_tuples/methods_for_tuples.py)
* 🐍 [Словари (dict) - пары ключ-значение](06_dicts/methods_for_dicts.py)
* 🐍 [Множества (set) - уникальные элементы](05_sets/methods_for_sets.py)

---

## 🔵 Модуль 4. Встроенные инструменты и итераторы
Разбор полезных инструментов, встроенных в Python "из коробки" для облегчения написания алгоритмов.

* 🐍 [Встроенные функции Python (Built-ins)](08_built_in_functions/built_in_functions.py)
* 🐍 [Генерация последовательностей: методы range()](07_range/methods_for_range.py)
* 🐍 [Параллельная итерация: методы zip()](10_zip/methods_for_zip.py)
* 🐍 [Логические операторы](09_logical_operators/methods_for_logical_operators.py)
* 🐍 [Распаковка * и ** (списки и словари)](11_unpacking/unpacking_lists.py) · [доп. примеры](11_unpacking/methods_for_unpacking.py)
* 🐍 [Обработка ошибок (try / except / raise)](12_errors/methods_for_errors.py)
* 🐍 [Lambda-функции](13_lambda/methods_for_lambda.py)
* 🐍 [Замыкания (closures)](14_closures/methods_for_closures.py)

---

## 🟣 Модуль 5. Функции и Методы
Организация блоков кода, повторное использование логики и разница в подходах.

* 📄 [Руководство по функциям (Основы `def`)](Functions_Guide.md)
* 📄 [Методы vs Функции (Полное руководство и разбор отличий)](Methods_vs_Functions_Guide.md)

---

## 🔴 Модуль 6. Продвинутые темы: ООП
Погружение в классы и внутреннее (магическое) устройство Python.

* 📄 [Классы и объекты — модуль курса (план и урок 1)](21_classes/CLASSES.md)
* 🐍 [Классы: конспект урока 1](21_classes/classes_guide.py)
* 🐍 [Атрибуты классов и экземпляров](21_classes/class_attributes_guide.py)
* 🐍 [Магические методы классов (dunder)](21_classes/magic_methods_guide.py)
* 🐍 [Наследование классов](21_classes/inheritance_guide.py)
* 🐍 [Статические методы: @staticmethod](21_classes/static_methods_guide.py)
* 📄 [Методы класса: @classmethod (модуль)](22_class_methods/CLASSMETHODS.md)
* 🐍 [Методы класса: class_methods_guide.py](22_class_methods/class_methods_guide.py)
* 📄 [Руководство по магическим методам (Dunder methods)](Magic_Methods_Guide.md)
* 🐍 [Примеры применения магических методов](15_magic_methods/magic_methods_examples.py)

---

## 📝 Модуль 7. Практические решения и Задачи
Подборка практических примеров и решений типичных задач по пройденным темам.

* 🐍 [01. Списки (Часть 1)](python-solutions/01.1-lists.py)
* 🐍 [01. Списки (Часть 2)](python-solutions/01.2-lists.py)
* 🐍 [02. Словари](python-solutions/02-dicts.py)
* 🐍 [03. Множества](python-solutions/03-sets.py)
* 🐍 [04. Функции](python-solutions/04-functions.py)
* 🐍 [05. Именованные аргументы (Часть 1)](python-solutions/05.1-keyword-args.py)
* 🐍 [05. Именованные аргументы (Часть 2)](python-solutions/05.2-keyword-args.py)
* 🐍 [06. Операторы](python-solutions/06-operators.py)
* 🐍 [07. Обработка исключений (try-except)](python-solutions/07-try-except.py)
* 🐍 [08. Условные операторы (if)](python-solutions/08-if.py)
* 🐍 [Условия: if / elif / else, тернарный оператор, match (примеры и задачи)](17_conditionals/conditionals_examples.py)
* 🐍 [Тернарный оператор: конспект и примеры](18_ternary_operator/ternary_operator_guide.py)
* 🐍 [09. Тернарный оператор (Часть 1)](python-solutions/09.1-ternary-operator.py)
* 🐍 [09. Тернарный оператор (Часть 2)](python-solutions/09.2-ternary-operator.py)
* 🐍 [Циклы в Python: for, while, range (конспект и комментарии)](19_loops/loops_guide.py)
* 📄 [Генераторы в Python (теория и примеры)](20_generators/GENERATORS.md)
* 🐍 [Генераторы: конспект generators_guide.py](20_generators/generators_guide.py)
* 🐍 [10. Цикл for in (Часть 1)](python-solutions/10.1-for-in.py)
* 🐍 [10. Цикл for in (Часть 2)](python-solutions/10.2-for-in.py)
* 🐍 [11. Функция filter](python-solutions/11-filter.py)
* 🐍 [12. Цикл while](python-solutions/12-while.py)
* 🐍 [13. Генераторы списков (Comprehensions 1)](python-solutions/13.1-comprehensions.py)
* 🐍 [13. Генераторы списков (Comprehensions 2)](python-solutions/13.2-comprehensions.py)
* 🐍 [14. Классы ООП](python-solutions/14-classes.py)
* 🐍 [15. Работа с JSON](python-solutions/15-JSON.py)
* 🐍 [16. Работа с файлами](python-solutions/16-files.py)
* 🐍 [17. Работа с паролями](python-solutions/17-passwords.py)

---

## 📌 Разное / Песочница
Файлы для экспериментов и запусков небольших блоков кода:
* 🐍 [main.py](main.py)

---

> **💡 Как пользоваться файлами:** Файлы с расширением `.md` (Markdown) содержат теорию и подробные конспекты. Файлы с расширением `.py` (Python) содержат готовый к запуску код, который можно тестировать, запуская прямо в вашем редакторе (VS Code или PyCharm).
