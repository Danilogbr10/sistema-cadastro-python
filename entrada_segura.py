while True:
    try:
        n = int(input("Digite um número inteiro: "))
        print(f"Você digitou {n}")
        break
    except ValueError:
        print("Erro! Digite um número válido.")
    except KeyboardInterrupt:
        print("\nEntrada interrompida pelo usuário.")
        break