num1 = float(input("Primeiro número: "))
num2 = float(input("Segundo número: "))

soma = num1 + num2
subtracao = num1 - num2
multiplicacao = num1 * num2

print(f"\nSoma = {soma}")
print(f"Subtração = {subtracao}")
print(f"Multiplicação = {multiplicacao}")

if num2 != 0:
    divisao = num1 / num2
    print(f"Divisão = {divisao}")
else:
    print("Divisão: Não é possível dividir por zero.")