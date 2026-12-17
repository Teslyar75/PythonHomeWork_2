# Решения задач (07_range) — см. TASKS.md


def sum_range(n: int) -> int:
    return sum(range(n + 1))


def even_numbers_up_to(n: int) -> list:
    return [i for i in range(n + 1) if i % 2 == 0]


def countdown_from(start: int) -> list:
    return list(range(start, 0, -1))


def step_slice_equivalent(lst: list, step: int) -> list:
    if step == 0:
        raise ValueError("step не может быть 0")
    return [lst[i] for i in range(0, len(lst), step)]


if __name__ == "__main__":
    assert sum_range(5) == 15
    assert even_numbers_up_to(5) == [0, 2, 4]
    assert countdown_from(4) == [4, 3, 2, 1]
    assert step_slice_equivalent([0, 1, 2, 3, 4], 2) == [0, 2, 4]
    print("07_range: ок")
