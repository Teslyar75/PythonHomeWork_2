# Генераторы в Python — конспект с примерами
# ==========================================
# Теория: GENERATORS.md
# Отдельные темы: examples/01_*.py … 05_*.py
# Запуск: python generators_guide.py

# ============================================================
# 1) Итерируемое, итератор, генератор
# ============================================================
# Итерируемый (iterable) — объект, по которому работает for.
# Итератор (iterator) — объект с __iter__ и __next__; помнит позицию.
# Генератор — частный случай итератора:
#   • generator expression:  (x*2 for x in data)
#   • генераторная функция:  def f(): yield x

data = [1, 2, 3]
it = iter(data)
_ = next(it), next(it), next(it)  # 1, 2, 3
# next(it)  -> StopIteration

# ============================================================
# 2) Generator expression — сокращённый for в ()
# ============================================================
# Как list comprehension, но круглые скобки — ленивый генератор.

squares_list = [x * x for x in range(4)]       # [0, 1, 4, 9] сразу
squares_gen = (x * x for x in range(4))         # generator object

gen_first = next(squares_gen)                   # 0
gen_rest = list(squares_gen)                    # [1, 4, 9]

# Скобки часто опускают — единственный аргумент функции:
sum_of_squares = sum(x * x for x in range(100))

# С условием:
positives_gen = (n for n in [-2, 1, 3, -1] if n > 0)
positives_list = list(positives_gen)            # [1, 3]

# ============================================================
# 3) next(), any(), all(), max() и генератор
# ============================================================

nums = [1, -2, 3, -4]
has_neg = any(n < 0 for n in nums)
all_pos_small = all(n > 0 for n in [1, 2, 3])
first_big = next((n for n in nums if n > 10), None)  # None

# ============================================================
# 4) Обход генератора циклом for
# ============================================================

evens_gen = (n for n in range(8) if n % 2 == 0)
evens_via_for = []
for value in evens_gen:
    evens_via_for.append(value)
# [0, 2, 4, 6]

# ============================================================
# 5) Генератор одноразовый
# ============================================================
# После полного прохода повторный list(gen) даст [].

g = (x for x in range(2))
_full = list(g)
_empty = list(g)

# ============================================================
# 6) Генераторная функция — yield
# ============================================================
# Вызов func() не выполняет тело до конца — возвращает генератор.
# yield отдаёт значение и сохраняет состояние функции.


def countdown(n: int):
    while n > 0:
        yield n
        n -= 1


_countdown_result = list(countdown(4))  # [4, 3, 2, 1]


def read_lines_mock(lines: list[str]):
    """Имитация построчного чтения — по одной строке за раз."""
    for line in lines:
        yield line.rstrip("\n")


_lines = list(read_lines_mock(["a\n", "b\n"]))

# ============================================================
# 7) yield from — делегирование
# ============================================================


def chain_iterables(first, second):
    yield from first
    yield from second


_chained = list(chain_iterables([1, 2], [3]))

# ============================================================
# 8) Встроенные ленивые итераторы
# ============================================================
# range, map, filter, enumerate, zip — не обязательно материализуют список.

_doubled = list(map(lambda x: x * 2, [1, 2, 3]))
_filtered = list(filter(lambda x: x > 1, [1, 2, 3]))

# ============================================================
# 9) Список vs генератор — когда что
# ============================================================
# | Нужно                         | Выбор                          |
# |-------------------------------|--------------------------------|
# | Весь результат, много проходов| list, []                       |
# | Один проход, экономия памяти  | (), yield                      |
# | sum / max / any / all         | sum(x for x in ...)            |
# | Сложное состояние, шаги       | def gen(): yield               |

# См. также: ../19_loops/loops_guide.py (разделы 14–21)


if __name__ == "__main__":
    print("=== Генераторы: демо ===\n")

    print("1) list vs gen:")
    print("   list:", squares_list)
    print("   gen first/rest:", gen_first, gen_rest)

    print("2) sum(x*x for x in range(10)):", sum(x * x for x in range(10)))
    print("3) positives:", positives_list)
    print("4) any/all/next:", has_neg, all_pos_small, first_big)
    print("5) for по генератору:", evens_via_for)
    print("6) одноразовость:", _full, "повтор:", _empty)
    print("7) countdown:", _countdown_result)
    print("8) yield from chain:", _chained)
    print("9) map/filter:", _doubled, _filtered)

    print("\n--- generators_guide.py: конец ---")
