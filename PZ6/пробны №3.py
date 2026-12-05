import random

N = int(input("Введите размер списка:"))
lst = []

if N < 6:
    print("Ввдети размер больше 6")
    
else:

    for i in range(N):
        lst.append(i)
    k = 2
    l = 5

    segmet = lst[k:l-1]
    segmet.reverse()
    lst[k:l-1] = segmet

    print(lst)