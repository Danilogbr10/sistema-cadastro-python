texto = input("Digite um texto para analisar: ")

# 1. Quantidade de caracteres
qtd_caracteres = len(texto)

# 2. Quantidade de palavras
qtd_palavras = len(texto.split())

# 3. Contagem de cada vogal
texto_lower = texto.lower()

vogais = {
    "a": texto_lower.count("a"),
    "e": texto_lower.count("e"),
    "i": texto_lower.count("i"),
    "o": texto_lower.count("o"),
    "u": texto_lower.count("u"),
}

# 4. Texto em maiúsculas
maiusculas = texto.upper()

# 5. Texto em minúsculas
minusculas = texto.lower()

# 6. Texto invertido
invertido = texto[::-1]

print("\n===== RELATÓRIO DO TEXTO =====")
print(f"Total de caracteres: {qtd_caracteres}")
print(f"Total de palavras: {qtd_palavras}")

print("\nContagem de vogais:")
for v, q in vogais.items():
    print(f"{v.upper()}: {q}")

print(f"\nMaiúsculas: {maiusculas}")
print(f"Minúsculas: {minusculas}")
print(f"Invertido: {invertido}")
