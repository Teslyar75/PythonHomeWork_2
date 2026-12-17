# Генераторные функции — yield
# ==============================
# Запуск: python examples/03_generator_function_yield.py


def countdown(n: int):
    """Отдаёт n, n-1, …, 1. При каждом yield функция «засыпает»."""
    while n > 0:
        yield n  # отдать значение наружу и приостановиться
        n -= 1
    # неявный return в конце — StopIteration


print("list(countdown(4)):", list(countdown(4)))

# Обход в for — под капотом next() до StopIteration
print("for по countdown(3):", end=" ")
for x in countdown(3):
    print(x, end=" ")
print()

# Локальное состояние сохраняется между yield
def accumulator():
    total = 0
    while True:
        value = yield total  # yield может принимать значение через .send()
        if value is None:
            break
        total += value


acc = accumulator()
next(acc)  # «запуск» генератора до первого yield
print("acc + 10:", acc.send(10))
print("acc + 5:", acc.send(5))
acc.close()

# Бесконечный генератор (осторожно: не делайте list() без ограничения!)
def naturals(start=1):
    n = start
    while True:
        yield n
        n += 1


gen_nat = naturals()
print("первые 5 натуральных:", [next(gen_nat) for _ in range(5)])

# Чтение файла построчно — типичный итератор (не обязательно yield)
# for line in open("data.txt"):
#     process(line)
