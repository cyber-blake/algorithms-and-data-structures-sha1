from random import randint
N = 10

a = []

for i in range(N):
    a.append(randint(1,99))
print(a)

for i in range(10-1):
    for j in range(10 - i - 1):
        if a[j] > a[j + 1]:
            a[j], a[j + 1] = a[j + 1], a[j]

print(a)