import re

nome = input("Nome: ")

while True:
    email = input("Email: ")
    if re.match(r"^[\w\.-]+@[\w\.-]+\.\w+$", email):
        break
    print("Email inválido!")

while True:
    senha = input("Senha: ")
    if re.match(r"^(?=.*\d).{8,}$", senha):
        break
    print("Senha fraca! Use 8 caracteres e um número.")

print("\nCadastro realizado com sucesso!")
print("Nome:", nome)
print("Email:", email)
