import random

print("=== JOGO DE ADIVINHAÇÃO ===")

numero_secreto = random.randint(1, 50)
tentativas = 0

while True:
    chute = int(input("Digite um número entre 1 e 50: "))
    tentativas += 1

    if chute < numero_secreto:
        print("🔼 Maior...")
    elif chute > numero_secreto:
        print("🔽 Menor...")
    else:
        print("\n🎉 Parabéns! Você acertou!")
        print(f"🔢 Número secreto: {numero_secreto}")
        print(f"📌 Tentativas: {tentativas}")
        break
