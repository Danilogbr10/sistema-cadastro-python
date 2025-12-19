# desafio2.py
class Animal:
    def falar(self):
        print("O animal faz um som")


class Cachorro(Animal):
    def falar(self):
        print("O cachorro late")


class Gato(Animal):
    def falar(self):
        print("O gato mia")


# Teste
if __name__ == "__main__":
    a = Animal()
    c = Cachorro()
    g = Gato()

    a.falar()
    c.falar()
    g.falar()