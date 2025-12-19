# acrescentar_mensagem.py
texto = input("Digite o texto adicional a ser acrescentado: ")

with open("mensagem.txt", "a", encoding="utf-8") as arquivo:
    arquivo.write("\n" + texto)

print("Texto acrescentado em 'mensagem.txt'!")
