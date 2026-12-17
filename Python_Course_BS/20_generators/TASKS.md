# Задачи: генераторы в Python

Материал: [GENERATORS.md](GENERATORS.md), [generators_guide.py](generators_guide.py)

1. Напишите **generator expression** и сохраните в переменную `gen`: кубы чисел `0..n-1`. Функция `cubes_generator(n: int)` возвращает этот генератор (не список). При `n <= 0` верните `(x for x in ())` или `iter(())`.

2. Напишите функцию `first_even(numbers: list[int]) -> int | None`: первое чётное число через **`next((n for n in numbers if n % 2 == 0), None)`**.

3. Напишите **генераторную функцию** `naturals_from(start: int)`, которая с `yield` отдаёт `start, start+1, start+2, ...` (бесконечно). Для проверки в тестах используйте `list` + срез первых k элементов в отдельной вспомогательной функции **не требуется** — тест вызовет `next` несколько раз.

4. Напишите генераторную функцию `repeat_value(value, times: int)`: отдаёт `value` ровно `times` раз. При `times <= 0` ничего не отдаёт.

5. Напишите функцию `flatten_one(rows: list[list[int]]) -> list[int]` через **`yield from`** в генераторной функции и `list(...)` снаружи (или цикл `for` по вызову генератора).
