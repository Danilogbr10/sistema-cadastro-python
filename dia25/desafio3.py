# Gravando
while True:
    n = input("Número (0 para sair): ")
    if n == "0":
        break
    with open("numeros.txt", "a") as f:
        f.write(n + "\n")

# Lendo e calculando
with open("numeros.txt", "r") as f:
    nums = []
    for x in f.read().splitlines():
        try:
            nums.append(float(x))
        except:
            print(f"Ignorado porque não é número: {x}")

print("Média:", sum(nums) / len(nums))
