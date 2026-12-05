import random

N = int(input("Введите размер списка:"))
lst = []
numbers = []

for i in range(N):
    lst.append(random.randint(-3 , 7))
for i in range(N - 1):
    if lst[i] > lst[i + 1]:
            numbers.append(i)


print("Список:",lst)
print("Номаера:",numbers)
print("Кол-ов:", len(numbers))