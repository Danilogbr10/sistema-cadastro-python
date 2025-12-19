# main_func.py
from funcionario import Funcionario

def menu():
    print("\n=== CADASTRO DE FUNCIONÁRIOS ===")
    print("1 - Adicionar funcionário")
    print("2 - Mostrar relatório")
    print("0 - Sair")

def main():
    funcionarios = []

    while True:
        menu()
        opc = input("Escolha: ")

        if opc == "1":
            nome = input("Nome: ")
            try:
                idade = int(input("Idade: "))
            except ValueError:
                print("Idade inválida! Use um número inteiro.")
                continue

            cargo = input("Cargo: ")
            salario_input = input("Salário: ")
            f = Funcionario(nome, idade, cargo, 0)
            if not f.set_salario(salario_input):
                print("Salário inválido! Cadastro cancelado.")
                continue

            funcionarios.append(f)
            print("Funcionário cadastrado!")

        elif opc == "2":
            if not funcionarios:
                print("Nenhum funcionário cadastrado.")
            else:
                print("\n=== RELATÓRIO ===")
                for i, fu in enumerate(funcionarios, start=1):
                    print(f"\nFuncionário {i}:")
                    fu.mostrar()

        elif opc == "0":
            print("Saindo...")
            break

        else:
            print("Opção inválida!")

if __name__ == "__main__":
    main()
# funcionario.py