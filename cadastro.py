def cadastrar(lista):
    nome = input("Nome: ")
    idade = int(input("Idade: "))
    email = input("Email: ")

    usuario = {
        "nome": nome,
        "idade": idade,
        "email": email
    }

    lista.append(usuario)
    print("Usuário cadastrado!\n")
