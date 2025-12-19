try:
    nome = input("Nome do arquivo: ")
    arquivo = open(nome, "r")
    conteudo = arquivo.read()
    print(conteudo)
except FileNotFoundError:
    print("Arquivo não encontrado!")