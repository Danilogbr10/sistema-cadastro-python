# pessoa.py
class Pessoa:
    def __init__(self, nome, idade):
        self.nome = nome
        self.__idade = None
        self.set_idade(idade)

    def get_idade(self):
        return self.__idade

    def set_idade(self, idade):
        if isinstance(idade, int) and idade >= 0:
            self.__idade = idade
            return True
        return False
