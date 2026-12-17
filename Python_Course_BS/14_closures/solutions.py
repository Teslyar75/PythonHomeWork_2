# Решения задач (14_closures) — см. TASKS.md


def make_counter():
    n = 0

    def count():
        nonlocal n
        n += 1
        return n

    return count


def make_multiplier(k: int):
    return lambda x: k * x


def make_accumulator(initial=0):
    total = initial

    def add(n):
        nonlocal total
        total += n
        return total

    return add


def make_greeter(prefix: str):
    def greet(name: str) -> str:
        return f"{prefix}, {name}!"

    return greet


if __name__ == "__main__":
    c = make_counter()
    assert c() == 1 and c() == 2
    assert make_multiplier(3)(4) == 12
    acc = make_accumulator(10)
    assert acc(5) == 15 and acc(2) == 17
    assert make_greeter("Hi")("Ann") == "Hi, Ann!"
    print("14_closures: ок")
