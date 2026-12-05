N = int(input("Введите размер списка: "))
K = int(input("Введите K: "))

A = []
for i in range(N):
    A.append(int(input(f"A[{i}] = ")))

for i in range(K - 1, N, K):
    print(A[i], end=" ")