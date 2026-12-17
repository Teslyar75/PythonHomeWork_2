# Решения задач (12_errors) — см. TASKS.md


def safe_divide(a, b):
    if b == 0:
        return None
    return a / b


def read_positive_int(s: str) -> int:
    n = int(s)
    if n <= 0:
        raise ValueError("not a positive int")
    return n


class TooShortError(Exception):
    pass


def check_password(pwd: str):
    if len(pwd) < 8:
        raise TooShortError("password too short")


def parse_two_ints(line: str) -> tuple:
    parts = line.split()
    if len(parts) != 2:
        raise ValueError("expected two integers")
    try:
        return int(parts[0]), int(parts[1])
    except ValueError:
        raise ValueError("expected two integers") from None


if __name__ == "__main__":
    assert safe_divide(10, 2) == 5 and safe_divide(1, 0) is None
    assert read_positive_int("5") == 5
    try:
        read_positive_int("-1")
    except ValueError as e:
        assert "positive" in str(e)
    try:
        check_password("short")
    except TooShortError:
        pass
    assert parse_two_ints("3 4") == (3, 4)
    print("12_errors: ок")
