# Задачи: встроенные функции

Файл с материалом: `built_in_functions.py`

1. Напишите функцию `safe_int_list(strings: list[str]) -> list[int | None]`: для каждой строки вернуть `int(s)` или `None`, если преобразование невозможно (без исключений наружу — перехватывайте `ValueError` внутри).
2. Напишите функцию `truthy_values(items: list) -> list`: вернуть только те элементы, для которых `bool(x)` истинно.
3. Напишите функцию `indexed_upper(words: list[str]) -> list[tuple[int, str]]`: пары `(индекс, слово_в_upper)` через `enumerate`.
4. Напишите функцию `product_if_all_numbers(*args) -> float | None`: если все аргументы — числа (`int` или `float`), вернуть произведение; иначе `None` (используйте `all` и проверку типов).
