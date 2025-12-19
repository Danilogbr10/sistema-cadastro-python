# criar_mensagem.py
frase = input("Digite uma frase: ")

with open("mensagem.txt", "w", encoding="utf-8") as arquivo:
    arquivo.write(frase)

print("Arquivo 'mensagem.txt' criado com sucesso!")
# criar_mensagem.py