print("=== Desafio 3 — Busca em Lista de Frutas ===")

# Passo 1: criar uma lista vazia
frutas = []

# Passo 2: pedir ao usuário para digitar frutas
for i in range(5):
    fruta = input(f"Digite o nome da {i+1}ª fruta: ").strip().lower()
    frutas.append(fruta)

# Passo 3: perguntar qual fruta buscar
busca = input("\nDigite o nome da fruta que deseja buscar: ").strip().lower()

# Passo 4: verificar se existe
if busca in frutas:
    print(f"✅ A fruta '{busca.capitalize()}' está na lista!")
else:
    print(f"❌ A fruta '{busca.capitalize()}' não foi encontrada.")
