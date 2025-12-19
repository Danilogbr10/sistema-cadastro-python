produtos = []

print("=== SISTEMA AVANÇADO DE PRODUTOS ===")

while True:
    nome = input("\nNome do produto (0 para encerrar): ")
    if nome == "0":
        break

    preco = float(input("Preço: R$ "))
    quantidade = int(input("Quantidade: "))

    produto = {
        "nome": nome,
        "preco": preco,
        "quantidade": quantidade
    }

    produtos.append(produto)

# ----------------------- RELATÓRIO -----------------------
print("\n=== RELATÓRIO FINAL ===")

if len(produtos) == 0:
    print("Nenhum produto cadastrado.")
else:
    # Total de produtos
    print(f"Total de produtos cadastrados: {len(produtos)}")

    # Valor total em estoque
    valor_total = sum(p["preco"] * p["quantidade"] for p in produtos)
    print(f"Valor total em estoque: R$ {valor_total:.2f}")

    # Produto mais caro
    mais_caro = max(produtos, key=lambda p: p["preco"])
    print(f"\nProduto mais caro: {mais_caro['nome']} (R$ {mais_caro['preco']:.2f})")

    # Produto com maior quantidade
    maior_qtd = max(produtos, key=lambda p: p["quantidade"])
    print(f"Produto com maior quantidade: {maior_qtd['nome']} ({maior_qtd['quantidade']} unidades)")

    # Lista ordenada
    print("\nProdutos em ordem alfabética:")
    produtos_ordenados = sorted(produtos, key=lambda p: p["nome"])
    
    for p in produtos_ordenados:
        print(f"- {p['nome']} (R$ {p['preco']:.2f}, qtd: {p['quantidade']})")

    # Exportar resumo como TUPLA
    resumo = tuple((p["nome"], p["preco"], p["quantidade"]) for p in produtos)
    print("\nExportação em tupla:")
    print(resumo)
