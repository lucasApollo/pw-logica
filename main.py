def aumento(sal1):
    return sal1 * 0.15

sal1 = float(input("Digite seu salário: R$"))

print(f"\nSeu novo salário é de R${aumento(sal1) + sal1:.2f}")