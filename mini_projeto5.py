# Mini Projeto Dia 5 — Sistema de Notas com Funções

def receber_notas():
    notas = []
    print("Digite as notas (digite -1 para parar):")
    while True:
        valor = float(input("Nota: "))
        if valor == -1:
            break
        notas.append(valor)
    return notas


def calcular_media(notas):
    if len(notas) == 0:
        return 0
    return sum(notas) / len(notas)


def mostrar_relatorio(notas):
    print("\n===== RELATÓRIO FINAL =====")
    print(f"Quantidade de notas: {len(notas)}")
    print(f"Média: {calcular_media(notas):.2f}")
    print(f"Maior nota: {max(notas)}")
    print(f"Menor nota: {min(notas)}")
    print("============================")
    

def main():
    notas = receber_notas()

    if len(notas) == 0:
        print("Nenhuma nota foi digitada.")
        return
    
    mostrar_relatorio(notas)


# Executa o programa
main()
