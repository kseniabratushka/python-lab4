def modify_set():
    A = set(input("Введіть множину символів (без пробілів): "))
    print("A:", A)

    x = input("Введіть символ x: ")

    if x in A:
        A.remove(x)
        print(f"Символ '{x}' є в A - видаляємо")
    else:
        A.add(x)
        print(f"Символ '{x}' не є в A - додаємо")

    print("B:", A)
    return A


modify_set()
