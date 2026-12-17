# Решения задач (11_unpacking) — см. TASKS.md


def first_last(seq):
    if len(seq) < 2:
        raise ValueError("нужно минимум 2 элемента")
    first, *_, last = seq
    return (first, last)


def spread(func, args_list):
    return func(*args_list)


def demo_func(a=0, b=0):
    return a, b


def defaults_from_dict(d):
    return demo_func(**d)


def merge_three_lists(x, y, z) -> list:
    return [*x, *y, *z]


if __name__ == "__main__":
    assert first_last([1, 2, 3, 4]) == (1, 4)
    assert spread(lambda a, b, c: a + b + c, [1, 2, 3]) == 6
    assert defaults_from_dict({"a": 5}) == (5, 0)
    assert merge_three_lists([1], [2], [3]) == [1, 2, 3]
    print("11_unpacking: ок")
