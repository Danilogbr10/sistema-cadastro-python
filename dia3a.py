pares = 0
impares = 0

print("=== Contador de Pares e Ímpares ===")

for i in range(1, 6):
    numero = int(input(f"Digite o {i}º número: "))

    if numero % 2 == 0:
        pares += 1
    else:
        impares += 1

print("\n=== Resultado ===")
print(f"Quantidade de números pares: {pares}")
print(f"Quantidade de números ímpares: {impares}")
