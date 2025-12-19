print("=== Cadastro de Informações ===")

pessoa = {
    "nome": input("Nome: "),
    "idade": int(input("Idade: ")),
    "cidade": input("Cidade: ")
}

print("\nChaves:", pessoa.keys())
print("Valores:", pessoa.values())
print("Itens (chave : valor):")

for chave, valor in pessoa.items():
    print(f"{chave} : {valor}")
