# funcionario.py
from pessoa import Pessoa

class Funcionario(Pessoa):
    def __init__(self, nome, idade, cargo, salario):
        super().__init__(nome, idade)
        self.cargo = cargo
        self.__salario = None
        self.set_salario(salario)

    def get_salario(self):
        return self.__salario

    def set_salario(self, salario):
        try:
            salario = float(salario)
        except (ValueError, TypeError):
            return False
        if salario >= 0:
            self.__salario = salario
            return True
        return False

    def mostrar(self):
        print(f"Nome: {self.nome}")
        print(f"Idade: {self.get_idade()}")
        print(f"Cargo: {self.cargo}")
        print(f"Salário: R$ {self.get_salario():.2f}")
