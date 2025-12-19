import re

email = input("Digite o email: ")

padrao = r"^[\w\.-]+@[\w\.-]+\.\w+$"

if re.match(padrao, email):
    print("Email válido")
else:
    print("Email inválido")
