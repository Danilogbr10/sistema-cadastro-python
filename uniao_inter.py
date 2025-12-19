print("=== DESAFIO 2 — UNIÃO, INTERSEÇÃO E DIFERENÇA ===")

grupo_a = set()
grupo_b = set()

print("\n--- Digite os nomes do GRUPO A (0 para parar) ---")
while True:
    nome = input("Nome: ")
    if nome == "0":
        break
    grupo_a.add(nome)

print("\n--- Digite os nomes do GRUPO B (0 para parar) ---")
while True:
    nome = input("Nome: ")
    if nome == "0":
        break
    grupo_b.add(nome)

# Operações com SET
uniao = grupo_a | grupo_b
intersecao = grupo_a & grupo_b
diferenca = grupo_a - grupo_b

print("\n===== RESULTADOS =====")
print(f"União: {sorted(uniao)}")
print(f"Interseção: {sorted(intersecao)}")
print(f"Diferença (A - B): {sorted(diferenca)}")
print("=======================")