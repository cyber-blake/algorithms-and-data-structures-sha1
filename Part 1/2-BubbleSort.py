from random import randint
N = 10

a = []

for i in range(N):
    a.append(randint(1,99))
print(a)

for i in range(N-1):
    for j in range(N - i - 1):
        if a[j] > a[j + 1]:
            x = a[j] # для наглядности 
            y = a[j + 1] # для наглядности 
            a[j], a[j + 1] = a[j + 1], a[j]

print(a)