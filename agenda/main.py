from contatos import adicionar, listar, buscar
from interface import mostrar_lista, mostrar_contato

print("=== AGENDA DE CONTATOS ===")

while True:
    print("\n1 - Adicionar contato")
    print("2 - Listar contatos")
    print("3 - Buscar contato")
    print("4 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        nome = input("Nome: ")
        telefone = input("Telefone: ")
        adicionar(nome, telefone)
        print("Contato adicionado!")

    elif opcao == "2":
        mostrar_lista(listar())

    elif opcao == "3":
        nome = input("Digite o nome para buscar: ")
        contato = buscar(nome)
        mostrar_contato(contato)

    elif opcao == "4":
        print("Saindo da agenda...")
        break

    else:
        print("Opção inválida. Tente novamente.")
