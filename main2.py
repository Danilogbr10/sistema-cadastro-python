produtos = []

print("=== Cadastro de Produtos ===")

for i in range(3):
    print(f"\nProduto {i+1}:")
    nome = input("Nome do produto: ")
    preco = float(input("Preço: R$ "))
    quantidade = int(input("Quantidade: "))

    produtos.append({
        "nome": nome,
        "preco": preco,
        "quantidade": quantidade
    })

# ---- Cálculos ----
total_itens = 0
total_valor = 0

for p in produtos:
    total_itens += p["quantidade"]
    total_valor += p["preco"] * p["quantidade"]

# ---- Relatório ----
print("\n=== RELATÓRIO FINAL ===")
print(f"Total de itens: {total_itens}")
print(f"Valor total em estoque: R$ {total_valor:.2f}")
