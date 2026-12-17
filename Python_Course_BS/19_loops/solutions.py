# Решения задач (19_loops) — см. TASKS.md


def sum_from_1_to(n: int) -> int:
    if n < 1:
        return 0
    total = 0
    for i in range(1, n + 1):
        total += i
    return total


def factorial(n: int) -> int:
    if n < 0:
        return 0
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def count_addends_until_sum_exceeds(limit: int) -> int:
    total = 0
    addend = 1
    count = 0
    while total <= limit:
        total += addend
        count += 1
        addend += 1
    return count


def has_adjacent_equal(numbers: list[int]) -> bool:
    for i in range(len(numbers) - 1):
        if numbers[i] == numbers[i + 1]:
            return True
    return False


def first_duplicate_index(numbers: list[int]) -> int | None:
    for i in range(len(numbers)):
        for j in range(i + 1, len(numbers)):
            if numbers[i] == numbers[j]:
                return i
    return None


def first_negative_index(numbers: list[int]) -> int | None:
    result = None
    for i, num in enumerate(numbers):
        if num < 0:
            result = i
            break
    return result


def sum_positive(numbers: list[int]) -> int:
    total = 0
    for num in numbers:
        if num <= 0:
            continue
        total += num
    return total


def count_elements_until(numbers: list[int], stop_value: int) -> int:
    count = 0
    for num in numbers:
        if num == stop_value:
            break
        count += 1
    return count


def uppercase_non_empty(strings: list[str]) -> list[str]:
    result: list[str] = []
    for s in strings:
        if s == "":
            continue
        result.append(s.upper())
    return result


def first_index_of(numbers: list[int], target: int) -> int | None:
    found_index = None
    for i, num in enumerate(numbers):
        if num == target:
            found_index = i
            break
    else:
        return None
    return found_index


def copy_until_negative(numbers: list[int]) -> list[int]:
    result: list[int] = []
    for num in numbers:
        if num < 0:
            break
        result.append(num)
    return result


def squares_list(n: int) -> list[int]:
    if n <= 0:
        return []
    return [i * i for i in range(n)]


def positives(numbers: list[int]) -> list[int]:
    return [n for n in numbers if n > 0]


def prices_over(prices: dict[str, int], threshold: int) -> dict[str, int]:
    return {name: price for name, price in prices.items() if price > threshold}


def unique_lengths(strings: list[str]) -> set[int]:
    return {len(s) for s in strings}


def total_squares_to(n: int) -> int:
    return sum(x * x for x in range(n))


def flatten(matrix: list[list[int]]) -> list[int]:
    return [x for row in matrix for x in row]


def even_count(numbers: list[int]) -> int:
    return sum(1 for n in numbers if n % 2 == 0)


def first_over(numbers: list[int], threshold: int) -> int | None:
    return next((n for n in numbers if n > threshold), None)


def any_negative(numbers: list[int]) -> bool:
    return any(n < 0 for n in numbers)


def max_word_length(words: list[str]) -> int:
    return max((len(w) for w in words), default=0)


def cubes_list(n: int) -> list[int]:
    if n <= 0:
        return []
    return list(x**3 for x in range(n))


def countdown(n: int):
    while n > 0:
        yield n
        n -= 1


def collect_generator(gen):
    result: list = []
    for item in gen:
        result.append(item)
    return result


if __name__ == "__main__":
    assert sum_from_1_to(0) == 0
    assert sum_from_1_to(5) == 15
    assert sum_from_1_to(1) == 1

    assert factorial(-1) == 0
    assert factorial(0) == 1
    assert factorial(5) == 120

    assert count_addends_until_sum_exceeds(5) == 3
    assert count_addends_until_sum_exceeds(0) == 1
    assert count_addends_until_sum_exceeds(6) == 4

    assert has_adjacent_equal([1, 2, 2, 3]) is True
    assert has_adjacent_equal([1, 2, 1]) is False
    assert has_adjacent_equal([]) is False
    assert has_adjacent_equal([7]) is False

    assert first_duplicate_index([1, 2, 3, 2]) == 1
    assert first_duplicate_index([3, 3]) == 0
    assert first_duplicate_index([1, 2, 3]) is None

    assert first_negative_index([1, 2, -3, -1]) == 2
    assert first_negative_index([1, 2, 3]) is None
    assert first_negative_index([]) is None

    assert sum_positive([1, -2, 3, 0, 5]) == 9
    assert sum_positive([-1, -2]) == 0
    assert sum_positive([]) == 0

    assert count_elements_until([1, 2, 9, 3], 9) == 2
    assert count_elements_until([1, 2, 3], 9) == 3
    assert count_elements_until([], 1) == 0

    assert uppercase_non_empty(["hi", "", "py"]) == ["HI", "PY"]
    assert uppercase_non_empty(["", ""]) == []
    assert uppercase_non_empty([]) == []

    assert first_index_of([10, 20, 30], 20) == 1
    assert first_index_of([10, 20, 30], 99) is None
    assert first_index_of([], 1) is None

    assert copy_until_negative([1, 2, -3, 4]) == [1, 2]
    assert copy_until_negative([1, 2, 3]) == [1, 2, 3]
    assert copy_until_negative([-1, 2]) == []

    assert squares_list(5) == [0, 1, 4, 9, 16]
    assert squares_list(0) == []
    assert squares_list(-3) == []

    assert positives([1, -2, 3, 0, 5]) == [1, 3, 5]
    assert positives([-1, -2]) == []
    assert positives([]) == []

    assert prices_over({"хлеб": 40, "молоко": 60}, 50) == {"молоко": 60}
    assert prices_over({"a": 10}, 10) == {}
    assert prices_over({}, 0) == {}

    assert unique_lengths(["hi", "py", "x"]) == {2, 1}
    assert unique_lengths(["", ""]) == {0}
    assert unique_lengths([]) == set()

    assert total_squares_to(4) == 14  # 0+1+4+9
    assert total_squares_to(0) == 0

    assert flatten([[1, 2], [3, 4]]) == [1, 2, 3, 4]
    assert flatten([[]]) == []
    assert flatten([]) == []

    assert even_count([1, 2, 3, 4]) == 2
    assert even_count([1, 3, 5]) == 0
    assert even_count([]) == 0

    assert first_over([1, 5, 3], 2) == 5
    assert first_over([1, 2, 3], 10) is None
    assert first_over([], 0) is None

    assert any_negative([1, -2, 3]) is True
    assert any_negative([1, 2, 3]) is False

    assert max_word_length(["hi", "python"]) == 6
    assert max_word_length([]) == 0

    assert cubes_list(4) == [0, 1, 8, 27]
    assert cubes_list(0) == []

    assert list(countdown(3)) == [3, 2, 1]
    assert list(countdown(0)) == []

    assert collect_generator(x * 2 for x in range(3)) == [0, 2, 4]
    assert collect_generator([]) == []

    print("19_loops: ок")
