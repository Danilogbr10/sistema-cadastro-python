def calculadora(a, b, operacao):
    if operacao == "+":
        return a + b
    elif operacao == "-":
        return a - b
    elif operacao == "*":
        return a * b
    elif operacao == "/":
        if b == 0:
            return "Erro: divisão por zero!"
        return a / b
    else:
        return "Operação inválida!"


# Programa principal
print("=== CALCULADORA ===")

num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))
op = input("Digite a operação (+, -, *, /): ")

resultado = calculadora(num1, num2, op)

print(f"Resultado: {resultado}")
