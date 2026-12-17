name = input("Enter your name: ")
print("Hello, " + name + "!")  

age = input("Enter your age: ")
print("You are " + age + " years old.")

yourCity = input("Enter your city: ")
print("You live in " + yourCity + ".")

print("You are " + name + " and you live in " + yourCity + ".")

def my_name(name):
    print("Hello, " + name + "!")
my_name("John")

def my_age(age):
    print("You are " + age + " years old.")
my_age(age)

# Демонстрация популярных строковых методов:
print("name.upper() " + name.upper())      # Все буквы в верхний регистр
print("name.lower() " + name.lower())      # Все буквы в нижний регистр
print("name.title() " + name.title())      # Первая буква каждого слова в верхний регистр
print("name.capitalize() " + name.capitalize()) # Первая буква строки в верхний регистр
print("name.swapcase() " + name.swapcase())   # Меняет регистр всех букв на противоположный


print(dir(name))
