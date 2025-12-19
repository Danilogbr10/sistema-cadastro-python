import random
import string

# 1 — Número aleatório
print("Número sorteado (1 a 100):", random.randint(1, 100))

# 2 — Sortear nome
nomes = ["Ana", "Pedro", "Lucas", "Iago", "Mariana"]
print("Nome sorteado:", random.choice(nomes))

# 3 — Gerar senha de 8 caracteres
caracteres = string.ascii_letters + string.digits
senha = ''.join(random.choice(caracteres) for _ in range(8))

print("Senha gerada:", senha)
