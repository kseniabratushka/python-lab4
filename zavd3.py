def delete_duplicates():
    A = list(map(int, input("Введіть список: ").split()))
    print("Список:", A)

    result = []
    for x in A:
        if x not in result:
            result.append(x)

    print("Список без повторень:", result)
    return result

delete_duplicates()