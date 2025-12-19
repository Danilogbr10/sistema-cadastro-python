import json

with open("alunos.json", "r", encoding="utf-8") as f:
    alunos = json.load(f)

print("\n=== RELATÓRIO ===")
soma = 0

for a in alunos:
    print(a["nome"], "-", a["nota"])
    soma += a["nota"]

print("Média da turma:", soma / len(alunos))
