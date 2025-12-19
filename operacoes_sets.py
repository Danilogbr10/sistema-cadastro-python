lista_a = input("Digite números da lista A separados por espaço: ").split()
lista_b = input("Digite números da lista B separados por espaço: ").split()

set_a = set(lista_a)
set_b = set(lista_b)

print("\nUnião:", set_a | set_b)
print("Interseção:", set_a & set_b)
print("Diferença (A - B):", set_a - set_b)
