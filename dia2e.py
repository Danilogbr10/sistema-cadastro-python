n1 = float(input("Digite o primeiro número: "))
n2 = float(input("Digite o segundo número: "))
n3 = float(input("Digite o terceiro número: "))

maior = n1  # assume que n1 é o maior

if n2 > maior:
    maior = n2
if n3 > maior:
    maior = n3

print(f"\nO maior número é: {maior}")
# Encontrar o maior número entre três números fornecidos pelo usuário