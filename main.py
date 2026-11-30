produtos = []
precos = []

while True:
    produtos = input("\nNome do produto ( ou 'sair' ): ")

    if produtos.lower() == "sair":
        break

    preco = float(input(f"Preço do {produtos}: R$ "))
    produtos.append(produtos)
    precos.append(preco)
    print(f"'{produtos}' adicionado com sucesso!")
          
print("\n===== LISTA DE COMPRAS =====")

if len(produtos) == 0:
    print("Lista vazia")
else:
    total = 0
    for i in range(len(produtos)):
        print(f"{i + 1}. {produtos[i]} - R${precos[i]:.2f}")
        total += precos[i]
    
    print(f"\nTotal: R$ {total:.2f}")
    print(f"Quantidade de itens: {len(produtos)}")