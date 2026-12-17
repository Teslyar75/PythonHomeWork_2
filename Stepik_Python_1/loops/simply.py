num = int(input())
flag = True

for i in range(2, num):
    if num % i == 0:  #  если исходное число делится на какое-либо отличное от 1 и самого себя
        flag = False

if num == 1:
    print('Это единица, она не простая и не составная') 
elif flag == True:
    print('Число простое')
else:
    print('Число составное')
print('--------------------------------')

total1 = 0
total2 = 0

for _ in range(5):
    num = int(input())

    if 2 <= num < 5:
        total1 += num

    if abs(num) <= 3:
        total2 += num

print(total1, total2)
print('--------------------------------') 

total = 0

for i in range(1, 6):
    total += i
    print(total, end='')