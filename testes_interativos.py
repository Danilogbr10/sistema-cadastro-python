from desafio1 import Aluno
from desafio2 import Cachorro, Gato
from desafio3 import Carro, Moto

# criar objetos dinamicamente
a = Aluno(input("Nome do aluno: "), float(input("Nota: ")))
a.mostrar()

c = Carro(input("Marca do carro: "), int(input("Portas: ")))
print("Carro:", c.marca, c.portas)

g = Gato()
g.falar()
