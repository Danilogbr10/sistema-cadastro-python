import json
import os

ARQUIVO = "usuarios.json"

# Carregar dados se existir
if os.path.exists(ARQUIVO):
    with open(ARQUIVO, "r", encoding="utf-8") as f:
        usuarios = json.load(f)
else:
    usuarios = []

def menu():
    print("\n1 - Cadastrar usuário")
    print("2 - Ver usuários")
    print("0 - Sair")

while True:
    menu()
    opc = input("Escolha: ")

    if opc == "1":
        nome = input("Nome: ")
        idade = int(input("Idade: "))

        usuarios.append({
            "nome": nome,
            "idade": idade
        })

        with open(ARQUIVO, "w", encoding="utf-8") as f:
            json.dump(usuarios, f, indent=4)

        print("Usuário cadastrado!")

    elif opc == "2":
        print("\n=== USUÁRIOS CADASTRADOS ===")
        for u in usuarios:
            print(f"Nome: {u['nome']} | Idade: {u['idade']}")

    elif opc == "0":
        print("Saindo...")
        break

    else:
        print("Opção inválida!")
