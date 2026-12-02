prod1 = input("Nome do produto 1: ")
prod2 = input("Nome do produto 2: ")
prod3 = input("Nome do produto 3: ")

prod1v = float(input("Valor do produto 1: "))
prod2v = float(input("Valor do produto 2: "))
prod3v = float(input("Valor do produto 3: "))

prod1q = int(input("Quantidade do produto 1: "))
prod2q = int(input("Quantidade do produto 2: "))
prod3q = int(input("Quantidade do produto 3: "))

valt1 = (prod1q * prod1v)
valt2 = (prod2q * prod2v)
valt3 = (prod3q * prod3v)

valt = (valt1 + valt2 + valt3)

print(f"O valor total das compras foi de {valt}")
