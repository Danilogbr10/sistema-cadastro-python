def maior(a, b, c):
    return max(a, b, c)


# Programa principal
print("=== MAIOR NÚMERO ===")

n1 = float(input("Digite o primeiro número: "))
n2 = float(input("Digite o segundo número: "))
n3 = float(input("Digite o terceiro número: "))

resultado = maior(n1, n2, n3)

print(f"O maior número é: {resultado}")
