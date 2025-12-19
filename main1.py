produtos = []

print("=== Cadastro de Produtos ===")

for i in range(3):
    print(f"\nProduto {i+1}:")
    nome = input("Nome do produto: ")
    preco = float(input("Preço: R$ "))
    quantidade = int(input("Quantidade: "))

    produto = {
        "nome": nome,
        "preco": preco,
        "quantidade": quantidade
    }

    produtos.append(produto)

print("\n=== Relatório de Produtos ===")
for p in produtos:
    print(f"\nProduto: {p['nome']}")
    print(f"Preço: R$ {p['preco']:.2f}")
    print(f"Quantidade: {p['quantidade']}")
