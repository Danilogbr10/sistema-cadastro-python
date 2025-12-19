clientes = []

print("=== SISTEMA DE CADASTRO DE CLIENTES ===")

while True:
    print("\n--- Novo Cliente ---")
    nome = input("Nome (0 para sair): ")

    if nome == "0":
        break

    idade = int(input("Idade: "))
    email = input("Email: ")

    cliente = {
        "nome": nome,
        "idade": idade,
        "email": email
    }

    clientes.append(cliente)

# ======= RELATÓRIO FINAL =======
print("\n=== RELATÓRIO DE CLIENTES ===")
print(f"Total de clientes cadastrados: {len(clientes)}")

for i, c in enumerate(clientes, start=1):
    print(f"\nCliente {i}:")
    print(f"Nome: {c['nome']}")
    print(f"Idade: {c['idade']}")
    print(f"Email: {c['email']}")
