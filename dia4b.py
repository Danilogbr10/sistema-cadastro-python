print("=== Desafio 1 — Lista de Nomes ===")

nomes = []

for i in range(5):
    nome = input(f"Digite o {i+1}º nome: ").strip().capitalize()
    nomes.append(nome)

print("\n=== Lista Original ===")
for n in nomes:
    print(n)

print("\n=== Lista em Ordem Alfabética ===")
for n in sorted(nomes):
    print(n)
