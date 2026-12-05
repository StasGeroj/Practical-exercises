import random

N = int(input("Введите размер списка:"))
number = []
lst = []

for i in range(N):
    lst.append(random.randint(-3, 7))

for i in range(N):
    if lst[i] > lst[i - 1]:
        number.append(i)


print("Список:",lst)
print("Номаера:",number)
print("Кол-ов:", len(number))