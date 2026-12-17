counter = 0
for i in range(1, 11):
    if i % 2 == 1:
        counter = counter + 1

print(counter)

prod = 1
for i in range(-7, -3, 1):
    if i < -5:
        prod = prod * i

print(prod)

total = 0
for i in range(10, 4, -1):
    total = total + i
    counter = counter + 1
    print(f"i={i}, total={total}, counter={counter}")  # Смотрим значения