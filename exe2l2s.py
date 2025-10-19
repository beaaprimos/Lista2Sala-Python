nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
media = (nota1 + nota2) / 2
if media >= 6.0:
    print(f"Aluno aprovado com média {media:.2f}")
else:
    exame = float(input("Digite a nota do exame: "))
    nova_media = (media + exame) / 2
    if nova_media >= 5.0:
        print(f"Aluno aprovado em exame com média {nova_media:.2f}")
    else:
        print(f"Aluno reprovado com média {nova_media:.2f}")