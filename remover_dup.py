nomes = set()

print("=== DESAFIO 1 — REMOVER DUPLICADOS ===")

while True:
    nome = input("Digite um nome (0 para sair): ")

    if nome == "0":
        break

    nomes.add(nome)

print("\n----- RELATÓRIO FINAL -----")
print(f"Total de nomes únicos: {len(nomes)}")

nomes_ordenados = sorted(nomes)
print("\nNomes em ordem alfabética:")
for n in nomes_ordenados:
    print(f"- {n}")
print("\nObrigado por usar o sistema!")