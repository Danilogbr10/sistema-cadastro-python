import csv

total_estoque = 0

with open("produtos.csv", "r", encoding="utf-8") as arquivo:
    leitor = csv.DictReader(arquivo)

    for item in leitor:
        nome = item["produto"]
        preco = float(item["preco"])
        qtd = int(item["quantidade"])

        print(f"{nome}: R$ {preco} x {qtd}")

        total_estoque += preco * qtd

print(f"\nValor total do estoque: R$ {total_estoque:.2f}")
# mini_projeto15.py