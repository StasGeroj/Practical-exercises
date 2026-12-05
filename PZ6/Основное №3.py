N = int(input("Введите размер списка: "))

A = []
for i in range(N):
    A.append(int(input(f"A[{i}] = ")))

for i in range(N - 1, 0, -1):
    A[i] = A[i - 1]

A[0] = 0

print(A)