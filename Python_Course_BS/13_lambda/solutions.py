# Решения задач (13_lambda) — см. TASKS.md

square = lambda x: x * x


def apply_twice(f, x):
    return f(f(x))


def sort_people_by_age(people: list) -> list:
    return sorted(people, key=lambda p: p[1])


def make_adder(n):
    return lambda x: x + n


if __name__ == "__main__":
    assert square(4) == 16
    assert apply_twice(square, 2) == 16
    assert sort_people_by_age([("Ann", 25), ("Bob", 20)]) == [("Bob", 20), ("Ann", 25)]
    assert make_adder(10)(5) == 15
    print("13_lambda: ок")
