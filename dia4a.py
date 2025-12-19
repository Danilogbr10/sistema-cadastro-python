print("=== Desafio 2 — Média de Notas ===")

notas = []

while True:
    nota = float(input("Digite uma nota (ou -1 para encerrar): "))
    if nota == -1:
        break
    notas.append(nota)

print("\n=== RESULTADO FINAL ===")

if len(notas) > 0:
    media = sum(notas) / len(notas)
    print(f"Quantidade de notas: {len(notas)}")
    print(f"Média final: {media:.2f}")
    print(f"Maior nota: {max(notas)}")
    print(f"Menor nota: {min(notas)}")
else:
    print("Nenhuma nota foi digitada.")
