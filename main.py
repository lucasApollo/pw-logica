frase = input("Digite uma frase: ")

palavra = frase.lower().split()
contagem = {}

for palavra in palavra:
    if palavra in contagem:
        contagem[palavra] =+ 1
    else:
        contagem[palavra] = 1

for palavra, quantidade in contagem.items():
    print(f"{palavra}: {quantidade}")