def hello():
    # print(f"Hello, {name}!")
    print("What is your name?")
    name = input()
    print(f"Hello, {name}!")


def hello_2(name):
    print(f"Hello, {name}!")


# hello()
hello_2("John")


print("--------------------------------")


def sum_two_numbers(a, b):
    return a + b


first_number = sum_two_numbers(1, 2)

print("first_number =", first_number)
print("sum_two_numbers(1, 2) =", sum_two_numbers(1, 2))
print("first_number + 10 =", first_number + 10)
print("sum_two_numbers(first_number, 10) =", sum_two_numbers(first_number, 10))


def sum_two_numbers_2(a, b):
    sum = a + b
    return sum


print("sum_two_numbers_2(1, 2) =", sum_two_numbers_2(2, 3))
print("--------------------------------")


print("number =", number := 10)
