N = int(input("Введіть кількість елементів масиву N: "))

arr = []
for i in range(N):
    x = float(input(f"Введіть елемент {i+1}: "))
    arr.append(x)

positive = []
for x in arr:
    if x > 0:
        positive.append(x)

print("Додатні елементи у зворотному порядку:")
for i in range(len(positive) - 1, -1, -1):
    print(positive[i], end=" ")