# Задачи: zip и параллельный обход

Файл с материалом: `methods_for_zip.py`

1. Напишите функцию `pairs_sum(a: list[int], b: list[int]) -> list[int]`: поэлементные суммы до минимальной длины (как `zip`).
2. Напишите функцию `transpose(matrix: list[list]) -> list[tuple]`: строки ↔ столбцы; используйте `zip(*matrix)` и приведите к списку кортежей.
3. Напишите функцию `longest_zip_fill(a: list, b: list, fill) -> list[tuple]`: как `zip`, но длина результата = max(len(a), len(b)); недостающие элементы заменить `fill`.
4. Напишите функцию `enumerate_from(items: list, start: int) -> list[tuple[int, object]]`: то же, что `list(enumerate(items, start))` — реализуйте через `zip` и `range`.
