def mostrar_lista(contatos):
    print("\n=== LISTA DE CONTATOS ===")
    if not contatos:
        print("Nenhum contato cadastrado.")
    for c in contatos:
        print(f"{c['nome']} — {c['telefone']}")
    print("===========================")


def mostrar_contato(contato):
    if contato:
        print(f"\nContato encontrado: {contato['nome']} — {contato['telefone']}")
    else:
        print("\nContato não encontrado.")
