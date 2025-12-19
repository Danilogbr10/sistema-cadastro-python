print("=== Mini-Projeto: Calculadora Segura ===")

def numero_valido(texto):
    while True:
        try:
            return float(input(texto))
        except ValueError:
            print("Entrada inválida! Digite um número.")

def operacao_valida():
    while True:
        op = input("Operação (+ - * /): ")
        if op in ["+", "-", "*", "/"]:
            return op
        print("Operação inválida! Tente novamente.")

# Entrada segura
n1 = numero_valido("Digite o primeiro número: ")
n2 = numero_valido("Digite o segundo número: ")
op = operacao_valida()

try:
    if op == "+":
        resultado = n1 + n2
    elif op == "-":
        resultado = n1 - n2
    elif op == "*":
        resultado = n1 * n2
    elif op == "/":
        resultado = n1 / n2  # pode gerar erro
    print(f"Resultado: {resultado}")
except ZeroDivisionError:
    print("Erro: não é possível dividir por zero!")
