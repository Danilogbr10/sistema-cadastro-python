lista = ["maçã", "banana", "uva"]

try:
    pos = int(input("Digite a posição que deseja acessar (0-2): "))
    print("Fruta selecionada:", lista[pos])

except IndexError:
    print("Erro: posição inválida!")

except ValueError:
    print("Erro: você deve digitar um número!")
