import re

valor = input("Digite um número: ")

if re.match(r"^\d+$", valor):
    print("Número válido")
else:
    print("Entrada inválida")
