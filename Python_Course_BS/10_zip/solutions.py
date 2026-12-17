# Решения задач (10_zip) — см. TASKS.md


def pairs_sum(a: list, b: list) -> list:
    return [x + y for x, y in zip(a, b)]


def transpose(matrix: list) -> list:
    if not matrix:
        return []
    return [tuple(row) for row in zip(*matrix)]


def longest_zip_fill(a: list, b: list, fill):
    n = max(len(a), len(b))
    aa = list(a) + [fill] * (n - len(a))
    bb = list(b) + [fill] * (n - len(b))
    return list(zip(aa, bb))


def enumerate_from(items: list, start: int) -> list:
    return list(zip(range(start, start + len(items)), items))


if __name__ == "__main__":
    assert pairs_sum([1, 2], [10, 20, 30]) == [11, 22]
    assert transpose([[1, 2], [3, 4]]) == [(1, 3), (2, 4)]
    assert longest_zip_fill([1, 2], [10], None) == [(1, 10), (2, None)]
    assert enumerate_from(["a", "b"], 5) == [(5, "a"), (6, "b")]
    print("10_zip: ок")
