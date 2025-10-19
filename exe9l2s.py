for i in range(2):
    num = int(input(f"Digite o número {i+1}: "))
    if num % 4 == 0 or num % 5 == 0:
        print(f"{num} é divisível por 4 ou 5")