def calcular_media(alunos):
    soma = 0
    for aluno in alunos:
        soma += aluno.nota
    return soma / len(alunos)
