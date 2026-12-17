# Решения задач (09_logical_operators) — см. TASKS.md


def in_range(x, a, b) -> bool:
    return a <= x <= b


def can_vote(age: int, has_id: bool) -> bool:
    return age >= 18 and has_id


def weekend_or_holiday(is_weekend: bool, is_holiday: bool) -> bool:
    return is_weekend or is_holiday


def valid_login(user: str, password: str) -> bool:
    u, p = user.strip(), password.strip()
    return bool(u) and bool(p) and len(p) >= 4


if __name__ == "__main__":
    assert in_range(5, 1, 10) is True and in_range(0, 1, 10) is False
    assert can_vote(20, True) is True and can_vote(17, True) is False
    assert weekend_or_holiday(False, True) is True
    assert valid_login("  a  ", "1234") is True
    assert valid_login("", "1234") is False
    print("09_logical_operators: ок")
