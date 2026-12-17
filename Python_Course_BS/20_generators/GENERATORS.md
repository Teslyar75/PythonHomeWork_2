# Генераторы в Python

Отдельный модуль курса. Код с комментариями:

| Файл | Содержание |
|------|------------|
| [generators_guide.py](generators_guide.py) | Полный конспект, все темы в одном файле |
| [examples/01_iterable_and_iterator.py](examples/01_iterable_and_iterator.py) | Итерируемые объекты, `iter`, `next` |
| [examples/02_generator_expression.py](examples/02_generator_expression.py) | `(x for x in ...)` |
| [examples/03_generator_function_yield.py](examples/03_generator_function_yield.py) | `def` + `yield` |
| [examples/04_builtin_and_itertools.py](examples/04_builtin_and_itertools.py) | `range`, `map`, `filter`, `enumerate` |
| [examples/05_yield_from.py](examples/05_yield_from.py) | `yield from` |

Связанные темы: [19_loops](../19_loops/loops_guide.py) (разделы 14–21 — comprehensions и generator expression).

Запуск конспекта: `python generators_guide.py`

---

## 1. Зачем нужны генераторы

Часто нужно обработать **много** данных или **поток** значений, но не хранить всё в памяти сразу (файл на гигабайты, бесконечная последовательность, длинный список).

**Генератор** в Python — особый вид **итератора**: отдаёт элементы **по одному**, **лениво**, только когда их запрашивают (`for`, `next()`, `list()` и т.д.).

Плюсы:

- экономия памяти;
- можно описать бесконечные или очень длинные последовательности;
- удобная композиция через цепочки (`map`, generator expression, `yield`).

---

## 2. Итерируемое и итератор

| Понятие | Что это | Пример |
|---------|---------|--------|
| **Итерируемый** (iterable) | Объект, по которому можно пройти в `for` | `list`, `str`, `dict`, `range` |
| **Итератор** (iterator) | Объект с методами `__next__()` и `__iter__()` | Результат `iter([1,2,3])` |
| **Генератор** | Итератор, созданный выражением `(… for …)` или функцией с `yield` | `(x*2 for x in data)` |

Цикл `for x in obj` внутри вызывает `iter(obj)` и затем многократно `next()` до `StopIteration`.

---

## 3. Generator expression — сокращённый `for` в `()`

Синтаксис как у list comprehension, но **круглые скобки**:

```python
# список сразу в памяти
squares_list = [x * x for x in range(5)]

# генератор — значения по запросу
squares_gen = (x * x for x in range(5))
```

Часто скобки опускают в аргументе функции:

```python
total = sum(x * x for x in range(100))
```

Подробные примеры: `examples/02_generator_expression.py`.

---

## 4. Генераторная функция — `yield`

Обычная функция с `return` отдаёт значение **один раз** и завершается.

Функция с **`yield`** при вызове возвращает **объект-генератор**; тело выполняется **порциями** при каждой итерации:

```python
def countdown(n):
    while n > 0:
        yield n
        n -= 1

for x in countdown(3):
    print(x)  # 3, 2, 1
```

`yield` «замораживает» функцию и сохраняет локальные переменные до следующего запроса.

Подробные примеры: `examples/03_generator_function_yield.py`.

---

## 5. `next()` и одноразовость

```python
g = (x for x in range(3))
next(g)  # 0
next(g)  # 1
list(g)  # [2] — остаток
list(g)  # [] — генератор уже исчерпан
```

Второй полный проход по тому же генератору даст пустую последовательность. Нужен новый объект: `(x for x in range(3))`.

---

## 6. Встроенные «генератороподобные» объекты

Не все они генераторы в узком смысле, но ведут себя лениво при итерации:

- `range(10)` — не строит список из 10 элементов;
- `map(func, iterable)`, `filter(func, iterable)`;
- `enumerate`, `zip`;
- `open("file.txt")` — строки по одной.

См. `examples/04_builtin_and_itertools.py`.

---

## 7. `yield from`

Делегирует итерацию другому итерируемому объекту (удобно для цепочек и рефакторинга):

```python
def chain(a, b):
    yield from a
    yield from b
```

См. `examples/05_yield_from.py`.

---

## 8. Когда что использовать

| Задача | Решение |
|--------|---------|
| Нужен готовый список, несколько проходов | `list`, list comprehension `[]` |
| Один проход, мало памяти | generator expression `()` |
| Сложная пошаговая логика, состояние | функция с `yield` |
| Сумма / максимум / проверка | `sum(gen)`, `max(gen)`, `any(gen)` |

---

## 9. Частые ошибки

1. **Повторный проход** по одному и тому же генератору — пустой результат.
2. **Путать** `[x for x in data]` и `(x for x in data)`.
3. **Забыть**, что `range` в Python 3 — не список, а отдельный тип с ленивой итерацией.
4. **Не вызывать** генераторную функцию: `countdown(3)` не печатает числа — нужен `for` или `list(countdown(3))`.

---

## 10. Задания

См. [TASKS.md](TASKS.md) и [solutions.py](solutions.py).
