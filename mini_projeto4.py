print("=== Mini-Projeto — Lista de Compras ===")

compras = []

while True:
    item = input("\nDigite um item para adicionar (ou 'sair' para encerrar): ").strip().lower()

    if item == "sair":
        break

    compras.append(item)
    print(f"✅ '{item}' adicionado à lista!")

print("\n=== Sua Lista de Compras ===")
for i, item in enumerate(compras, start=1):
    print(f"{i}. {item.capitalize()}")
