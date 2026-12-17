# Задачи: циклы (`for`, `while`, `range`, `break`, `continue`, comprehensions, генераторы)

Файл с материалом: `loops_guide.py`  
— разделы 4–7: `break`, `continue`, `else` у цикла, вложенные циклы  
— разделы 14–19: list / dict / set comprehension  
— разделы 18, 20–21: generator expression `(… for … in …)`, `yield`, `next`, `any` / `all`

1. Напишите функцию `sum_from_1_to(n: int) -> int`: сумма целых чисел от `1` до `n` включительно. При `n < 1` верните `0`. Используйте цикл `for` и `range` (без формулы `n * (n + 1) // 2`).

2. Напишите функцию `factorial(n: int) -> int`: факториал для `n >= 0` (`0! == 1`). При `n < 0` верните `0`. Используйте цикл (например `for` по `range` или `while`).

3. Напишите функцию `count_addends_until_sum_exceeds(limit: int) -> int`. Начните с `total = 0`, затем в цикле `while` прибавляйте к `total` числа `1, 2, 3, ...` по одному на итерацию, пока `total` **не станет строго больше** `limit`. Верните, сколько слагаемых было добавлено. Пример: при `limit == 5` добавляются `1 + 2 + 3`, сумма `6 > 5`, ответ `3`.

4. Напишите функцию `has_adjacent_equal(numbers: list[int]) -> bool`: есть ли в списке два соседних одинаковых элемента. Используйте цикл `for` (например по `range(len(numbers) - 1)`). Пустой список и список из одного элемента — `False`.

5. Напишите функцию `first_duplicate_index(numbers: list[int]) -> int | None`: минимальный индекс `i`, для которого значение `numbers[i]` встречается ещё раз правее (существует `j > i` с тем же значением). Если такого индекса нет — верните `None`. Решение с вложенными циклами допустимо; не используйте `collections.Counter`.

---

## `break` и `continue`

6. Напишите функцию `first_negative_index(numbers: list[int]) -> int | None`: индекс **первого** отрицательного элемента в списке. Если отрицательных нет — верните `None`. Используйте **`break`** (после того как индекс найден, дальше список не перебирайте).

7. Напишите функцию `sum_positive(numbers: list[int]) -> int`: сумма только **положительных** чисел (`> 0`). Ноль и отрицательные пропускайте через **`continue`**.

8. Напишите функцию `count_elements_until(numbers: list[int], stop_value: int) -> int`: сколько элементов подряд с **начала** списка до первого вхождения `stop_value` (**сам** `stop_value` не считайте). Если `stop_value` в списке нет — верните `len(numbers)`. Используйте **`break`**.  
   Примеры: `count_elements_until([1, 2, 9, 3], 9) == 2`; `count_elements_until([1, 2, 3], 9) == 3`.

9. Напишите функцию `uppercase_non_empty(strings: list[str]) -> list[str]`: новый список из **непустых** строк в верхнем регистре (`.upper()`). Пустые строки `""` пропускайте через **`continue`**.  
   Пример: `uppercase_non_empty(["hi", "", "py"]) == ["HI", "PY"]`.

10. Напишите функцию `first_index_of(numbers: list[int], target: int) -> int | None`: индекс **первого** вхождения `target` в списке. Если элемента нет — `None`. Используйте **`break`**. После цикла можно использовать блок **`else`** у `for` (см. `loops_guide.py`, раздел 6), чтобы отличить «не нашли» от «нашли».

11. Напишите функцию `copy_until_negative(numbers: list[int]) -> list[int]`: новый список из элементов исходного **с начала** до первого отрицательного (**отрицательный** в результат не включайте). Если отрицательных нет — скопируйте весь список. Используйте **`break`**.

---

## Comprehensions (сокращённый `for`)

12. Напишите функцию `squares_list(n: int) -> list[int]`: список квадратов `0*0, 1*1, …, (n-1)*(n-1)`. Используйте **list comprehension** (без цикла `append`). При `n <= 0` верните `[]`.

13. Напишите функцию `positives(numbers: list[int]) -> list[int]`: только положительные числа (`> 0`) в том же порядке. Используйте **list comprehension** с `if`.

14. Напишите функцию `prices_over(prices: dict[str, int], threshold: int) -> dict[str, int]`: новый словарь только с парами, где цена **строго больше** `threshold`. Используйте **dict comprehension**.

15. Напишите функцию `unique_lengths(strings: list[str]) -> set[int]`: множество **уникальных** длин строк. Используйте **set comprehension**.

16. Напишите функцию `total_squares_to(n: int) -> int`: сумма квадратов `0*0 + 1*1 + … + (n-1)*(n-1)`. Используйте **`sum(...)`** и **generator expression** `(x * x for x in range(n))`, без построения списка в памяти.

17. Напишите функцию `flatten(matrix: list[list[int]]) -> list[int]`: один список из всех элементов матрицы (строки слева направо, сверху вниз). Используйте **вложенный** list comprehension: `[x for row in matrix for x in row]`.

---

## Генераторы (generator expression и `yield`)

18. Напишите функцию `even_count(numbers: list[int]) -> int`: сколько **чётных** чисел в списке. Используйте **`sum(1 for n in numbers if …)`** (generator expression внутри `sum`).

19. Напишите функцию `first_over(numbers: list[int], threshold: int) -> int | None`: **первое** число строго больше `threshold`, иначе `None`. Используйте **`next((n for n in numbers if …), None)`**.

20. Напишите функцию `any_negative(numbers: list[int]) -> bool`: есть ли отрицательное число. Используйте **`any(n < 0 for n in numbers)`**.

21. Напишите функцию `max_word_length(words: list[str]) -> int`: максимальная длина строки в списке. Пустой список — `0`. Используйте **`max((len(w) for w in words), default=0)`**.

22. Напишите функцию `cubes_list(n: int) -> list[int]`: список кубов `0³, 1³, …, (n-1)³`. Используйте **`list(x ** 3 for x in range(n))`** (generator expression + `list`). При `n <= 0` — `[]`.

23. Напишите **генераторную функцию** `countdown(n: int)` с **`yield`**: при итерации отдаёт числа `n, n-1, …, 1`. При `n <= 0` генератор пустой.  
   Проверка: `list(countdown(3)) == [3, 2, 1]`.

24. Напишите функцию `collect_generator(gen)` -> `list`: принимает любой итерируемый объект (в т.ч. generator expression) и возвращает список всех элементов, обходя **`for item in gen`**. Не используйте встроенный `list(gen)` — только цикл `for`.
