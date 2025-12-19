with open("nomes.txt", "r") as f:
    nomes = f.read().splitlines()

print("Total:", len(nomes))
print("Ordenados:")
for n in sorted(nomes):
    print(n)
