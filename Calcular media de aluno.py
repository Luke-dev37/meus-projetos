# Programa para calcular a média de 3 alunos e verificar aprovação

for i in range(1, 4):
    print(f"Aluno {i}:")
    nota1 = float(input("Digite a primeira nota: "))
    nota2 = float(input("Digite a segunda nota: "))
    nota3 = float(input("Digite a terceira nota: "))
    media = (nota1 + nota2 + nota3) / 3

    if media < 3:
        print(f"Média: {media:.2f} - Reprovado\n")
    elif 3 <= media < 5:
        print(f"media: {media:.2f} - o aluno devera fazer a prova um novo Exame\n")
    elif media > 5 and media < 7:
        print(f"Média: {media:.2f} - Recuperação\n")
    if media >= 7:
        print(f"Média: {media:.2f} - Aprovado\n")