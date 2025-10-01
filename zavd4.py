def five_min():
    A = list(map(int, input("Введіть список: ").split()))
    print("Список:", A)

    sorted_list = sorted(A)

    result = sorted_list[:5]

    print("Перші п'ять мінімальних елементів:", result)
    return result

five_min()