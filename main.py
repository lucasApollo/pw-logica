horas = float(input("Quantas horas você trabalha por dia? "))
diast = int(input("Quantos dias você trabalhou essa semana? "))
horast = horas * diast
valorh = horast * 20
valorht = valorh * 4

print(f"\nVocê trabalha {horas} horas por dia, trabalhou {diast} dias na semana, trabalhou por {horast} horas semanais e ganha R$ 20,00 P/H")
print(f"Você ganha R${valorh} por semana e R${valorht} por mês")