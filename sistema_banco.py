class Conta:
    def __init__(self, nome, saldo):
        self.nome = nome
        self.saldo = saldo

    def depositar(self, valor):
        self.saldo += valor
        print("Depósito realizado!")

    def sacar(self, valor):
        if valor > self.saldo:
            print("Saldo insuficiente!")
        else:
            self.saldo -= valor
            print("Saque realizado!")

    def mostrar_saldo(self):
        print(f"Saldo de {self.nome}: R$ {self.saldo:.2f}")


class ContaPoupanca(Conta):
    def aplicar_juros(self):
        self.saldo += self.saldo * 0.05
        print("Juros aplicados!")


conta = ContaPoupanca("Iago", 1000)

conta.mostrar_saldo()
conta.depositar(500)
conta.sacar(200)
conta.aplicar_juros()
conta.mostrar_saldo()
