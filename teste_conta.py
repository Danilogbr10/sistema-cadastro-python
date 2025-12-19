# teste_conta.py
from conta import Conta

c = Conta("Iago", 100.0)
print("Saldo inicial:", c.ver_saldo())      # 100.0

c.depositar(50)
print("Após depósito de 50:", c.ver_saldo())  # 150.0

ok = c.sacar(30)
print("Saque 30 OK?", ok, "Saldo:", c.ver_saldo())  # 120.0

ok = c.sacar(200)
print("Saque 200 OK?", ok, "Saldo:", c.ver_saldo())  # False, 120.0
