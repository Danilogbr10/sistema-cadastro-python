def calcular(a, b, op):
    if op == "+":
        return a + b
    elif op == "-":
        return a - b
    elif op == "*":
        return a * b
    elif op == "/":
        if b == 0:
            raise ZeroDivisionError("Divisão por zero!")  # erro manual
        return a / b
    else:
        raise ValueError("Operação inválida!")  # erro manual


try:
    a = float(input("Digite o primeiro número: "))
    b = float(input("Digite o segundo número: "))
    op = input("Operação (+ - * /): ")

    resultado = calcular(a, b, op)
    print("Resultado:", resultado)

except ValueError as erro:
    print("Erro:", erro)

except ZeroDivisionError as erro:
    print("Erro:", erro)
