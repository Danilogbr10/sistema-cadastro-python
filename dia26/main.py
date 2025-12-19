import json
import os

ARQUIVO = "dados.json"

def carregar():
    if os.path.exists(ARQUIVO):
        with open(ARQUIVO, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def salvar(dados):
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(dados, f, indent=4, ensure_ascii=False)

usuarios = carregar()

while True:
    print("\n1 - Cadastrar usuário")
    print("2 - Listar usuários")
    print("0 - Sair")
    op = input("Escolha: ")

    if op == "1":
        nome = input("Nome: ")
        idade = int(input("Idade: "))
        usuarios.append({"nome": nome, "idade": idade})
        salvar(usuarios)
        print("Usuário salvo!")

    elif op == "2":
        print("\n=== USUÁRIOS ===")
        for u in usuarios:
            print(u["nome"], "-", u["idade"])

    elif op == "0":
        print("Saindo...")
        break

    else:
        print("Opção inválida!")
