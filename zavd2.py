n = 7

a = [[(n - (j - (n - 1 - i))) * (j >= n - 1 - i) for j in range(n)] for i in range(n)]

for r in a:
    print(*r)