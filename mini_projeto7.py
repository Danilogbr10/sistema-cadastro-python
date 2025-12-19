usuarios = []
emails_cadastrados = set()

print("=== SISTEMA DE CONTROLE DE ACESSO ===")

# -------- CADASTRO DE USUÁRIOS --------
while True:
    print("\n--- Novo Usuário ---")
    email = input("Email (0 para sair): ")

    if email == "0":
        break

    # Impedir duplicação usando SET
    if email in emails_cadastrados:
        print("ERRO: Este email já está cadastrado.")
        continue

    nome = input("Nome: ")
    idade = int(input("Idade: "))

    usuarios.append({"nome": nome, "idade": idade, "email": email})
    emails_cadastrados.add(email)

    print("Usuário cadastrado com sucesso!")

# -------- ÁREA DE LOGIN --------
print("\n=== ÁREA DE LOGIN ===")

email_login = input("Digite seu email: ")
idade_login = int(input("Digite sua idade: "))

acesso = (email_login in emails_cadastrados) and (idade_login >= 18)

# Operador ternário
msg = "ACESSO PERMITIDO" if acesso else "ACESSO NEGADO"
print(msg)

# -------- RELATÓRIO FINAL --------
print("\n=== RELATÓRIO DO SISTEMA ===")
print(f"Total de usuários cadastrados: {len(usuarios)}")

usuarios_ordenados = sorted(usuarios, key=lambda u: u["nome"])

print("\nLista de usuários:")
for u in usuarios_ordenados:
    print(f"- {u['nome']} ({u['email']}, {u['idade']} anos)")

print("\nSet de e-mails cadastrados:")
print(emails_cadastrados)
