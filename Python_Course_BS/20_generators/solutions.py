# Решения задач (20_generators) — см. TASKS.md


def cubes_generator(n: int):
    if n <= 0:
        return (x for x in ())
    return (x**3 for x in range(n))


def first_even(numbers: list[int]) -> int | None:
    return next((n for n in numbers if n % 2 == 0), None)


def naturals_from(start: int):
    n = start
    while True:
        yield n
        n += 1


def repeat_value(value, times: int):
    for _ in range(times):
        yield value


def _flatten_gen(rows: list[list[int]]):
    for row in rows:
        yield from row


def flatten_one(rows: list[list[int]]) -> list[int]:
    return list(_flatten_gen(rows))


if __name__ == "__main__":
    assert list(cubes_generator(4)) == [0, 1, 8, 27]
    assert list(cubes_generator(0)) == []

    assert first_even([1, 3, 4, 5]) == 4
    assert first_even([1, 3, 5]) is None

    g = naturals_from(10)
    assert [next(g) for _ in range(4)] == [10, 11, 12, 13]

    assert list(repeat_value("x", 3)) == ["x", "x", "x"]
    assert list(repeat_value(1, 0)) == []

    assert flatten_one([[1, 2], [3]]) == [1, 2, 3]
    assert flatten_one([]) == []

    print("20_generators: ок")
