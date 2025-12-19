import random

def gerar_numero():
    return random.randint(1, 100)

def gerar_par():
    n = random.randint(1, 100)
    if n % 2 == 0:
        return n
    return n + 1  # garante que será par

def gerar_impar():
    n = random.randint(1, 100)
    if n % 2 != 0:
        return n
    return n + 1  # garante que será ímpar
