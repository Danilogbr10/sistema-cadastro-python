estoque = set()

def menu():
    print("\n=== SISTEMA DE ESTOQUE ===")
    print("1 - Adicionar produto")
    print("2 - Remover produto")
    print("3 - Ver todos os produtos")
    print("4 - Quantidade de produtos")
    print("0 - Sair")

while True:
    menu()
    opc = input("Escolha: ")

    if opc == "1":
        produto = input("Nome do produto: ")
        estoque.add(produto)
        print("Produto adicionado!")

    elif opc == "2":
        produto = input("Produto para remover: ")
        if produto in estoque:
            estoque.remove(produto)
            print("Removido com sucesso!")
        else:
            print("Produto não encontrado!")

    elif opc == "3":
        print("\n=== PRODUTOS NO ESTOQUE ===")
        for item in sorted(estoque):
            print("-", item)

    elif opc == "4":
        print(f"Total de produtos: {len(estoque)}")

    elif opc == "0":
        print("Saindo do sistema...")
        break

    else:
        print("Opção inválida!")
# Mini Projeto 10: Sistema de Estoque com Conjuntos