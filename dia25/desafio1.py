while True:
    nome = input("Digite um nome (0 para sair): ")
    if nome == "0":
        break
    with open("nomes.txt", "a") as f:
        f.write(nome + "\n")
print("Nomes salvos com sucesso!")