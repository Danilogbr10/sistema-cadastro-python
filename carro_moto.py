# carro_moto.py
from veiculo import Veiculo

class Carro(Veiculo):
    def __init__(self, marca, modelo, portas):
        super().__init__(marca, modelo)
        self.portas = portas

    def mostrar_info(self):
        return f"{super().mostrar_info()} - {self.portas} portas"

class Moto(Veiculo):
    def __init__(self, marca, modelo, cilindradas):
        super().__init__(marca, modelo)
        self.cilindradas = cilindradas

    def mostrar_info(self):
        return f"{super().mostrar_info()} - {self.cilindradas} cc"
