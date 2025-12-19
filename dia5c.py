def obter_idade():
    return int(input("Digite sua idade: "))

def verificar_maioridade(idade):
    if idade >= 18:
        return "Maior de idade"
    return "Menor de idade"

idade = obter_idade()
print(verificar_maioridade(idade))
