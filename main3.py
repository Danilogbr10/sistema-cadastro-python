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

# ---- Busca ----
print("\n=== BUSCA DE PRODUTO ===")
busca = input("Digite o nome do produto que deseja encontrar: ")

encontrado = False

for p in produtos:
    if p["nome"].lower() == busca.lower():   # comparação sem case
        print("\nProduto encontrado!")
        print(f"Nome: {p['nome']}")
        print(f"Preço: R$ {p['preco']:.2f}")
        print(f"Quantidade: {p['quantidade']}")
        encontrado = True
        break

if not encontrado:
    print("\nProduto não encontrado na lista.")
