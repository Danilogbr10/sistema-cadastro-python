import json
import os
import re
from datetime import datetime

ARQUIVO = "usuarios.json"

# ---------- Funções ----------
def carregar_usuarios():
    if os.path.exists(ARQUIVO):
        with open(ARQUIVO, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def salvar_usuarios(usuarios):
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(usuarios, f, indent=4, ensure_ascii=False)

def validar_email(email):
    return re.match(r"^[\w\.-]+@[\w\.-]+\.\w+$", email)

def validar_senha(senha):
    return re.match(r"^(?=.*\d).{8,}$", senha)

# ---------- Programa ----------
usuarios = carregar_usuarios()

while True:
    print("\n=== MENU ===")
    print("1 - Cadastrar usuário")
    print("2 - Listar usuários")
    print("0 - Sair")

    opcao = input("Escolha: ")

    if opcao == "1":
        nome = input("Nome: ")

        while True:
            email = input("Email: ")
            if validar_email(email):
                break
            print("Email inválido!")

        while True:
            senha = input("Senha: ")
            if validar_senha(senha):
                break
            print("Senha fraca (mín. 8 caracteres e 1 número)")

        data = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

        usuarios.append({
            "nome": nome,
            "email": email,
            "data_cadastro": data
        })

        salvar_usuarios(usuarios)
        print("Usuário cadastrado com sucesso!")

    elif opcao == "2":
        print("\n=== USUÁRIOS CADASTRADOS ===")
        if not usuarios:
            print("Nenhum usuário cadastrado.")
        for u in usuarios:
            print(f"{u['nome']} | {u['email']} | {u['data_cadastro']}")

    elif opcao == "0":
        print("Encerrando sistema...")
        break

    else:
        print("Opção inválida!")
