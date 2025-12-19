alunos = []

print("=== Cadastro de Alunos ===")

while True:
    nome = input("\nNome (digite 'sair' para encerrar): ")
    if nome.lower() == "sair":
        break
    
    nota = float(input("Nota: "))
    alunos.append({"nome": nome, "nota": nota})

# Relatório final
print("\n=== RELATÓRIO ===")

if len(alunos) == 0:
    print("Nenhum aluno cadastrado.")
else:
    # total
    total = len(alunos)
    print(f"Total de alunos: {total}")

    # média
    media = sum(a["nota"] for a in alunos) / total
    print(f"Média da turma: {media:.2f}")

    # maior e menor
    maior = max(alunos, key=lambda a: a["nota"])
    menor = min(alunos, key=lambda a: a["nota"])

    print(f"\nAluno com MAIOR nota: {maior['nome']} ({maior['nota']})")
    print(f"Aluno com MENOR nota: {menor['nome']} ({menor['nota']})")
