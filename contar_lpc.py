try:
    with open("frase.txt", "r", encoding="utf-8") as arquivo:
        texto = arquivo.read()

        linhas = texto.splitlines()
        palavras = texto.split()
        caracteres = len(texto)

        print(f"Total de linhas: {len(linhas)}")
        print(f"Total de palavras: {len(palavras)}")
        print(f"Total de caracteres: {caracteres}")

except FileNotFoundError:
    print("O arquivo 'frase.txt' ainda não existe!")
