# desafio1.py
class Pessoa:
    def __init__(self, nome):
        self.nome = nome


class Aluno(Pessoa):
    def __init__(self, nome, nota):
        super().__init__(nome)   # chama o construtor da classe pai
        self.nota = nota

    def mostrar(self):
        print(f"Nome: {self.nome}")
        print(f"Nota: {self.nota}")


# Teste
if __name__ == "__main__":
    a1 = Aluno("Iago", 9)
    a1.mostrar()
