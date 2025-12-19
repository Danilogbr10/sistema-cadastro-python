# conta.py
class Conta:
    def __init__(self, titular, saldo_inicial=0.0):
        self.titular = titular
        self.__saldo = float(saldo_inicial)  # atributo privado

    def depositar(self, valor):
        if valor > 0:
            self.__saldo += valor
            return True
        return False

    def sacar(self, valor):
        if valor > 0 and valor <= self.__saldo:
            self.__saldo -= valor
            return True
        return False

    def ver_saldo(self):
        return self.__saldo
