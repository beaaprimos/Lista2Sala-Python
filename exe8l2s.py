for i in range(3):
    num = int(input(f"Digite o número {i+1}: "))
    if num % 2 == 0 and num % 3 == 0:
        print(f"{num} é divisível por 2 e 3")