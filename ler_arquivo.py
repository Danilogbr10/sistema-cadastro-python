try:
    with open("frase.txt", "r", encoding="utf-8") as arquivo:
        conteudo = arquivo.read()
        print("\nConteúdo do arquivo:")
        print(conteudo)
except FileNotFoundError:
    print("O arquivo 'frase.txt' não existe ainda!")
