texto = input("Digite um texto: ").lower()

vogais = "aeiou"
contador = 0

for letra in texto:
    if letra in vogais:
        contador += 1

print(f"Quantidade de vogais: {contador}")
