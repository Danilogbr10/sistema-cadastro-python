print("=== Sistema de Login Simples ===\n")

usuario_correto = "admin"
senha_correta = "1234"

usuario = input("Usuário: ")
senha = input("Senha: ")

print("\nProcessando...\n")

if usuario == usuario_correto and senha == senha_correta:
    print("✅ Login realizado com sucesso!")
else:
    print("❌ Usuário ou senha incorretos!")
print("=== Mini-Projeto — Cadastro e Relatório de Usuário ===\n")