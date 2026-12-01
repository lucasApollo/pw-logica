def situacao(nota):
    if nota >= 7:
        return "Aprovado"
    elif nota >= 5:
        return "Recuperação"
    else:
        return "Reprovado"

nome = input("Qual o seu nome? ")
nota = float(input("Qual nota você tirou? "))

print(f"O aluno {nome} tirou {nota} na prova")
print(situacao(nota))
