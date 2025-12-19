# teste_aluno.py
from aluno import Aluno

a = Aluno("Ana", 7.5)
print(a.nome, a.get_nota(), a.status())   # Ana 7.5 Aprovado

ok = a.set_nota(11)                       # inválido
print("set_nota(11) returned", ok, "nota:", a.get_nota())

ok = a.set_nota(5.5)
print("set_nota(5.5) returned", ok, "nota:", a.get_nota(), a.status())
