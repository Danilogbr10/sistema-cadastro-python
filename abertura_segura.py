print("=== Desafio 3 — Abertura segura de arquivo ===")

nome_arquivo = input("Digite o nome do arquivo (ex: dados.txt): ")

try:
    with open(nome_arquivo, "r", encoding="utf-8") as arquivo:
        conteudo = arquivo.read()
        print("\nConteúdo do arquivo:")
        print(conteudo)
except FileNotFoundError:
    print("Erro: arquivo não encontrado!")
