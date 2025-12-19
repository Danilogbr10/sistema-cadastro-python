nomes = []

print("Digite nomes (0 para parar):")
while True:
    nome = input("Nome: ")
    if nome == "0":
        break
    nomes.append(nome)

sem_duplicatas = set(nomes)

print("\nLista original:", nomes)
print("Sem duplicatas:", list(sem_duplicatas))
