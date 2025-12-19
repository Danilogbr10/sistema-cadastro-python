try:
    a = float(input("Digite o primeiro número: "))
    b = float(input("Digite o segundo número: "))

    resultado = a / b
    print("Resultado:", resultado)

except ValueError:
    print("Por favor, digite apenas números!")

except ZeroDivisionError:
    print("Não é possível dividir por zero!")
