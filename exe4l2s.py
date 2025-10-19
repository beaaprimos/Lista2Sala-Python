A = float(input("Lado A: "))
B = float(input("Lado B: "))
C = float(input("Lado C: "))
if A < B + C and B < A + C and C < A + B:
    if A == B == C:
        print("Triângulo equilátero")
    elif A == B or A == C or B == C:
        print("Triângulo isósceles")
    else:
        print("Triângulo escaleno")
else:
    print("Os lados fornecidos não formam um triângulo")