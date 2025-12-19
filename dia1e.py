print("=== Verificador de Idade ===")

idade = int(input("Digite sua idade: "))

if idade < 0:
    print("Idade inválida! Você digitou um valor negativo.")

elif idade < 18:
    print("Você é menor de idade.")

elif idade < 60:
    print("Você é adulto.")

else:
    print("Você é idoso.")
