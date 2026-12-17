# Примеры методов для работы со списками (листами) в Python:

my_list = [1, 2, 3, 2, 4]
print("my_list: ", my_list)

# append() - добавляет элемент в конец списка
my_list.append(5)            # [1, 2, 3, 2, 4, 5]
print("my_list.append(5): ", my_list)

# insert() - вставляет элемент по индексу
my_list.insert(1, 'a')       # [1, 'a', 2, 3, 2, 4, 5]
print("my_list.insert(1, 'a'): ", my_list)

# extend() - расширяет список другим списком
my_list.extend([6, 7])       # [1, 'a', 2, 3, 2, 4, 5, 6, 7]
print("my_list.extend([6, 7]): ", my_list)

# remove() - удаляет первый элемент по значению
my_list.remove(2)            # [1, 'a', 3, 2, 4, 5, 6, 7]
print("my_list.remove(2): ", my_list)


# pop() - удаляет и возвращает элемент по индексу (по умолчанию последний)
el = my_list.pop()           # el = 7, my_list = [1, 'a', 3, 2, 4, 5, 6]
el2 = my_list.pop(1)         # el2 = 'a', my_list = [1, 3, 2, 4, 5, 6]
print("my_list.pop(): ", my_list)


# index() - возвращает индекс первого вхождения элемента
idx = my_list.index(4)       # idx = 3
print("my_list.index(4): ", idx)

# count() - считает количество вхождений элемента
c = my_list.count(2)         # c = 1
print("my_list.count(2): ", c)
# reverse() - разворачивает список (инвертирует порядок)
my_list.reverse()            # [6, 5, 4, 2, 3, 1]
print("my_list.reverse(): ", my_list)
# sort() - сортирует список по возрастанию
my_list.sort()               # [1, 2, 3, 4, 5, 6]
print("my_list.sort(): ", my_list)
# clear() - удаляет все элементы списка
my_list.clear()              # []
print("my_list.clear(): ", my_list)  
# Копирование списков
a = [1, 2, 3]
b = a.copy()
# или b = list(a)
# или b = a[:]
# Теперь изменение b не затронет a
print("b: ", b)    
print('--- Примеры методов над list завершены ---')
