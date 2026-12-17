# Решения задач (17_conditionals) — см. TASKS.md


def letter_grade(score: int) -> str:
    if score < 0 or score > 100:
        return "error"
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    return "F"


def absolute_value(x: float) -> float:
    if x < 0:
        return -x
    return x


def ticket_price(age: int, is_student: bool) -> int:
    if age < 7:
        return 0
    if age <= 17:
        return 200
    if is_student and 18 <= age <= 25:
        return 250
    return 500


def describe_sign(n: int) -> str:
    return "positive" if n > 0 else ("negative" if n < 0 else "zero")


def is_leap_year(year: int) -> bool:
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)


if __name__ == "__main__":
    assert letter_grade(95) == "A"
    assert letter_grade(89) == "B"
    assert letter_grade(0) == "F"
    assert letter_grade(101) == "error"

    assert absolute_value(-3.5) == 3.5
    assert absolute_value(0) == 0
    assert absolute_value(7) == 7

    assert ticket_price(5, False) == 0
    assert ticket_price(10, False) == 200
    assert ticket_price(20, True) == 250
    assert ticket_price(20, False) == 500
    assert ticket_price(22, True) == 250
    assert ticket_price(30, True) == 500

    assert describe_sign(5) == "positive"
    assert describe_sign(-1) == "negative"
    assert describe_sign(0) == "zero"

    assert is_leap_year(2000) is True
    assert is_leap_year(1900) is False
    assert is_leap_year(2024) is True
    assert is_leap_year(2023) is False

    print("17_conditionals: ок")
