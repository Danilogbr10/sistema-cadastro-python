from aluno import Aluno
from funcoes import calcular_media

alunos = []

while True:
    nome = input("Nome (0 para sair): ")
    if nome == "0":
        break

    nota = float(input("Nota: "))
    alunos.append(Aluno(nome, nota))

print("\n=== RELATÓRIO DE ALUNOS ===")
for a in alunos:
    a.mostrar()

print("\nMédia da turma:", calcular_media(alunos))
