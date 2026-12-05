'''Дана строка, содержащая полное имя файла. Выделить из этой строки название
последнего каталога (без символов «\»). Если файл содержится в корневом каталоге,
то вывести символ «\ ».'''

path = input("Введите полное имя файла: ")

pos = -1
for i in range(len(path)):
    if path[i] == "\\":
        pos = i

if pos == -1:
    print("\\")
else:
    catalog = ""
    for i in range(pos + 1, len(path)):
        catalog += path[i]
    print(catalog)