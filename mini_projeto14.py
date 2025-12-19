def criar_arquivo(nome):
    with open(nome, "w", encoding="utf-8") as f:
        f.write("")
    print(f"Arquivo '{nome}' criado com sucesso!")


def escrever_no_arquivo(nome):
    texto = input("Digite o texto que deseja salvar: ")
    with open(nome, "w", encoding="utf-8") as f:
        f.write(texto)
    print("Texto salvo!")


def ler_arquivo(nome):
    try:
        with open(nome, "r", encoding="utf-8") as f:
            print("\n--- Conteúdo do arquivo ---")
            print(f.read())
    except FileNotFoundError:
        print("Arquivo não encontrado.")


def adicionar_no_arquivo(nome):
    texto = input("Digite o texto a adicionar: ")
    with open(nome, "a", encoding="utf-8") as f:
        f.write("\n" + texto)
    print("Texto adicionado!")


def menu():
    arquivo = "anotacoes.txt"

    while True:
        print("\n1 - Criar arquivo")
        print("2 - Escrever (substituir)")
        print("3 - Ler arquivo")
        print("4 - Adicionar texto")
        print("0 - Sair")

        opc = input("Escolha: ")

        if opc == "1":
            criar_arquivo(arquivo)
        elif opc == "2":
            escrever_no_arquivo(arquivo)
        elif opc == "3":
            ler_arquivo(arquivo)
        elif opc == "4":
            adicionar_no_arquivo(arquivo)
        elif opc == "0":
            print("Saindo...")
            break
        else:
            print("Opção inválida!")


menu()
