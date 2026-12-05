N = int(input("Введите размер списка: "))

A = []
for i in range(N):
    A.append(int(input(f"A[{i}] = ")))

count = 0
for i in range(1, N - 1):
    if (A[i] > A[i - 1] and A[i] > A[i + 1]) or (A[i] < A[i - 1] and A[i] < A[i + 1]):
        count += 1

print("Количество промежутков монотонности:", count + 1)