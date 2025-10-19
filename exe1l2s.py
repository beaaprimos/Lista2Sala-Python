nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
nota3 = float(input("Digite a terceira nota: "))
media = (nota1 + nota2 + nota3) / 3
if media >= 6.0:
    print(f"Aluno aprovado com média {media:.2f}")
else:
    print(f"Aluno reprovado com média {media:.2f}")