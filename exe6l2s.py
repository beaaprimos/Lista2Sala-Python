import math
A = float(input("Coeficiente A: "))
B = float(input("Coeficiente B: "))
C = float(input("Coeficiente C: "))
delta = B**2 - 4*A*C
if A == 0:
    print("Não é uma equação de segundo grau")
elif delta < 0:
    print("Não existem raízes reais")
else:
    x1 = (-B + math.sqrt(delta)) / (2*A)
    x2 = (-B - math.sqrt(delta)) / (2*A)
    print(f"As raízes da equação são: x1 = {x1:.2f}, x2 = {x2:.2f}")