import os

ARQUIVO = "notas.txt"

def mostrar_menu():
    print("\n=== BLOCO DE NOTAS ===")
    print("1 - Nova anotação")
    print("2 - Ver anotações")
    print("3 - Limpar tudo")
    print("0 - Sair")

while True:
    mostrar_menu()
    opc = input("Escolha: ")

    if opc == "1":
        anotacao = input("Digite sua anotação: ")
        with open(ARQUIVO, "a", encoding="utf-8") as arq:
            arq.write(anotacao + "\n")
        print("Anotação salva com sucesso!")

    elif opc == "2":
        if not os.path.exists(ARQUIVO):
            print("Nenhuma anotação encontrada ainda.")
        else:
            print("\n=== SUAS ANOTAÇÕES ===")
            with open(ARQUIVO, "r", encoding="utf-8") as arq:
                print(arq.read())

    elif opc == "3":
        open(ARQUIVO, "w").close()
        print("Todas as anotações foram apagadas!")

    elif opc == "0":
        print("Encerrando...")
        break

    else:
        print("Opção inválida!")
