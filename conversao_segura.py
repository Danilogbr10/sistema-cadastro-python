try:
    n = float(input("Digite um número: "))
    print("Você digitou:", n)

except ValueError:
    print("Erro: isso não é um número válido!")
