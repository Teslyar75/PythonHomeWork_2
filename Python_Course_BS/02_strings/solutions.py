# Решения задач (02_strings) — см. TASKS.md


def normalize_spaces(s: str) -> str:
    return " ".join(s.split())


def is_palindrome(s: str) -> bool:
    cleaned = "".join(ch.lower() for ch in s if not ch.isspace())
    return cleaned == cleaned[::-1]


def mask_email(email: str) -> str:
    if "@" not in email:
        return email
    local, _, domain = email.partition("@")
    if not local:
        return email
    return f"{local[0]}***@{domain}"


def count_vowels(s: str) -> int:
    vowels = set("aeiou")
    return sum(1 for ch in s.lower() if ch in vowels)


if __name__ == "__main__":
    assert normalize_spaces("  a   b  c  ") == "a b c"
    assert is_palindrome("А роза упала на лапу Азора") is True
    assert mask_email("user@mail.com") == "u***@mail.com"
    assert count_vowels("Hello") == 2
    print("02_strings: ок")
