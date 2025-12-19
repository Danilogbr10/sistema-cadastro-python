print("=== Desafio 3 — Verificador de Par ou Ímpar ===")

while True:
    numero = int(input("\nDigite um número: "))

    if numero % 2 == 0:
        print(f"O número {numero} é PAR.", end=" ")
    else:
        print(f"O número {numero} é ÍMPAR.", end=" ")

    if numero > 0:
        print("E é POSITIVO.")
    elif numero < 0:
        print("E é NEGATIVO.")
    else:
        print("E é ZERO.")

    continuar = input("\nDeseja verificar outro número? (s/n): ").lower()
    if continuar != "s":
        print("\nPrograma finalizado!")
        break
