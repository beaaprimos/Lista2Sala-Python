valores = []
for i in range(3):
    valores.append(float(input(f"Digite o valor {i+1}: ")))
valores.sort()
print("Valores em ordem crescente:", valores)