print("=== Desafio 2 — Número válido ===")

while True:
    try:
        numero = float(input("Digite um número válido: "))
        break
    except ValueError:
        print("Entrada inválida! Tente novamente.")

print(f"Número aceito: {numero}\n")
