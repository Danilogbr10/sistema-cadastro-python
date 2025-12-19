# sistema_produtos.py
class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco

    def mostrar(self):
        print(f"Produto: {self.nome} | Preço: R$ {self.preco:.2f}")


def menu():
    print("\n1 - Cadastrar produto")
    print("2 - Mostrar produtos")
    print("0 - Sair")


def main():
    produtos = []

    while True:
        menu()
        opc = input("Escolha: ")

        if opc == "1":
            nome = input("Nome do produto: ")
            try:
                preco = float(input("Preço: R$ "))
            except ValueError:
                print("Preço inválido! Use números (ex: 59.90).")
                continue

            p = Produto(nome, preco)
            produtos.append(p)
            print("Produto cadastrado!")

        elif opc == "2":
            if not produtos:
                print("Nenhum produto cadastrado.")
            else:
                print("\n=== LISTA DE PRODUTOS ===")
                for p in produtos:
                    p.mostrar()

        elif opc == "0":
            print("Saindo...")
            break

        else:
            print("Opção inválida! Tente novamente.")


if __name__ == "__main__":
    main()
# teste_aluno.py