# desafio3.py
class Veiculo:
    def __init__(self, marca):
        self.marca = marca


class Carro(Veiculo):
    def __init__(self, marca, portas):
        super().__init__(marca)
        self.portas = portas


class Moto(Veiculo):
    def __init__(self, marca, cilindradas):
        super().__init__(marca)
        self.cilindradas = cilindradas


# Teste
if __name__ == "__main__":
    c1 = Carro("Toyota", 4)
    m1 = Moto("Honda", 160)

    print(c1.marca, c1.portas)
    print(m1.marca, m1.cilindradas)
