def leia_numero(msg):
    while True:
        try:
            return float(input(msg))
        except ValueError:
            print("Entrada inválida! Digite um número.")


def calculadora():
    print("=== CALCULADORA SEGURA ===")

    while True:
        n1 = leia_numero("Primeiro número: ")
        n2 = leia_numero("Segundo número: ")
        op = input("Operação (+ - * /) ou 0 para sair: ")

        if op == "0":
            print("Saindo...")
            break

        try:
            if op == "+":
                print("Resultado:", n1 + n2)
            elif op == "-":
                print("Resultado:", n1 - n2)
            elif op == "*":
                print("Resultado:", n1 * n2)
            elif op == "/":
                print("Resultado:", n1 / n2)
            else:
                print("Operação inválida!")
        except ZeroDivisionError:
            print("Erro: não é possível dividir por zero.")
        print()
        

calculadora()
