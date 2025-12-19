import re

senha = input("Digite a senha: ")

padrao = r"^(?=.*\d).{8,}$"

if re.match(padrao, senha):
    print("Senha forte")
else:
    print("Senha fraca")
