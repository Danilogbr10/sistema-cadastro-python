print("=== Soma dos Números Positivos ===")

soma = 0

while True:
    numero = float(input("Digite um número (0 para sair): "))

    if numero == 0:
        break  # encerra o loop

    if numero > 0:
        soma += numero  # soma apenas os positivos

print(f"\nA soma dos números positivos é: {soma}")
