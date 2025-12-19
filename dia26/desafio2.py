import json

alunos = []

while True:
    nome = input("Nome do aluno (0 para sair): ")
    if nome == "0":
        break
    nota = float(input("Nota: "))
    alunos.append({"nome": nome, "nota": nota})

with open("alunos.json", "w", encoding="utf-8") as f:
    json.dump(alunos, f, indent=4, ensure_ascii=False)

print("Alunos salvos no JSON!")
