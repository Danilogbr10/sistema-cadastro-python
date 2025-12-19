import json

pessoa = {
    "nome": input("Nome: "),
    "idade": int(input("Idade: "))
}

with open("pessoa.json", "w", encoding="utf-8") as f:
    json.dump(pessoa, f, indent=4, ensure_ascii=False)

print("Arquivo salvo!")

with open("pessoa.json", "r", encoding="utf-8") as f:
    dados = json.load(f)

print("Dados lidos do JSON:")
print(dados)
