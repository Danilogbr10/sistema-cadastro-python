print("=== DESAFIO 3 — CADASTRO DE PRODUTOS ===")

produtos = []

while True:
    nome = input("\nNome do produto (0 para parar): ")

    if nome == "0":
        break

    preco = float(input("Preço: R$ "))
    qtd = int(input("Quantidade: "))

    produtos.append({
        "nome": nome,
        "preco": preco,
        "quantidade": qtd
    })

# --- Relatórios ---

print("\n===== RELATÓRIO FINAL =====")

# Lista completa
print("\nProdutos cadastrados:")
for p in produtos:
    print(f"- {p['nome']} | R${p['preco']:.2f} | Quantidade: {p['quantidade']}")

# Valor total do estoque
total_estoque = sum(p["preco"] * p["quantidade"] for p in produtos)
print(f"\nValor total do estoque: R$ {total_estoque:.2f}")

# Produto mais caro
produto_caro = max(produtos, key=lambda p: p["preco"])
print(f"\nProduto mais caro: {produto_caro['nome']} (R$ {produto_caro['preco']:.2f})")

# Produto com maior quantidade
produto_mais_qtd = max(produtos, key=lambda p: p["quantidade"])
print(f"Produto com maior quantidade: {produto_mais_qtd['nome']} ({produto_mais_qtd['quantidade']} unidades)")
print("===========================")