def mostrar(lista):
    print("\n=== Relatório de Usuários ===")
    for u in lista:
        print(f"Nome: {u['nome']}, Idade: {u['idade']}, Email: {u['email']}")
    print()
# relatorio.py