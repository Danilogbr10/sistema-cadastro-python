# teste_veiculos.py
from carro_moto import Carro, Moto

c = Carro("Toyota", "Corolla", 4)
m = Moto("Honda", "CB 500", 500)

print(c.mostrar_info())   # Toyota Corolla - 4 portas
print(m.mostrar_info())   # Honda CB 500 - 500 cc
