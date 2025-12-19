print("=== Calculadora Simples ===")

# Recebe os números
a = float(input("Digite o primeiro número: "))
b = float(input("Digite o segundo número: "))

# Mostra as opções
print("\nEscolha a operação:")
print("1 - Soma")
print("2 - Subtração")
print("3 - Multiplicação")
print("4 - Divisão")

op = input("\nDigite o número da operação: ")

# Executa a operação escolhida
if op == "1":
    resultado = a + b
    print("\nResultado:", resultado)

elif op == "2":
    resultado = a - b
    print("\nResultado:", resultado)

elif op == "3":
    resultado = a * b
    print("\nResultado:", resultado)

elif op == "4":
    if b != 0:
        resultado = a / b
        print("\nResultado:", resultado)
    else:
        print("\nErro: divisão por zero!")

else:
    print("\nOpção inválida!")
