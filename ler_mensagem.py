# ler_mensagem.py
try:
    with open("mensagem.txt", "r", encoding="utf-8") as arquivo:
        conteudo = arquivo.read()
        print("\nConteúdo do arquivo:")
        print(conteudo)
except FileNotFoundError:
    print("O arquivo 'mensagem.txt' não existe ainda! Execute primeiro criar_mensagem.py")
