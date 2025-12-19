from datetime import datetime

texto = input("Digite uma anotação: ")

agora = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

with open("registro.txt", "a", encoding="utf-8") as f:
    f.write(f"[{agora}] {texto}\n")

print("Registro salvo com data e hora!")
