
agenda = {}

agenda["Ana"] = "51 99999-1111"
agenda["Bruno"] = "51 11111-1111"
agenda["Carla"] = "51 99999-9999"

print("Telefone da Ana: ", agenda["Ana"])
print("Telefone do Diego: ", agenda.get("Diego", "Não cadastrado"))

agenda["Bruno"] = "51 96666-7777"

del agenda["Carla"]

print("\n===== AGENDA =====")
for nome, telefone in agenda.items():
    print(f"{nome}: {telefone}")

print(f"\nTotal de contatos: {len(agenda)}")

if "Ana" in agenda:
    print("Ana está na agenda")
