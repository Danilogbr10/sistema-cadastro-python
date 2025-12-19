contatos = []

def adicionar(nome, telefone):
    contatos.append({"nome": nome, "telefone": telefone})


def listar():
    return contatos


def buscar(nome):
    for c in contatos:
        if c["nome"].lower() == nome.lower():
            return c
    return None
