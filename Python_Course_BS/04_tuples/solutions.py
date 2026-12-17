# Решения задач (04_tuples) — см. TASKS.md


def swap_pair(t: tuple):
    if len(t) != 2:
        raise ValueError("ожидается пара")
    return (t[1], t[0])


def min_max(numbers: tuple):
    if not numbers:
        raise ValueError("пустой кортеж")
    return (min(numbers), max(numbers))


def zip_to_dict(keys: tuple, values: tuple) -> dict:
    return dict(zip(keys, values))


def head_tail(seq: tuple):
    if not seq:
        raise ValueError("пустой кортеж")
    return (seq[0], seq[1:])


if __name__ == "__main__":
    assert swap_pair((1, 2)) == (2, 1)
    assert min_max((3, 1, 4)) == (1, 4)
    assert zip_to_dict(("a", "b"), (1, 2, 3)) == {"a": 1, "b": 2}
    assert head_tail((1, 2, 3)) == (1, (2, 3))
    assert head_tail((9,)) == (9, ())
    print("04_tuples: ок")
