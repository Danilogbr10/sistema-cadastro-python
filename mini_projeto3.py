print("=== Mini-Projeto — Cadastro de Pessoas ===")

pessoas = []

while True:
    nome = input("\nNome: ")
    idade = int(input("Idade: "))

    pessoas.append({"nome": nome, "idade": idade})

    continuar = input("Deseja cadastrar outra pessoa? (s/n): ").lower()
    if continuar != "s":
        break

print("\n=== Relatório de Pessoas Cadastradas ===")
for p in pessoas:
    print(f"Nome: {p['nome']}, Idade: {p['idade']}")
