usuario = str(input("Usuário: "))
senha = int(input("Senha: "))
if(usuario == "admin" and senha == 123):
    print("Acesso total")
elif(usuario == "professor" and senha == 123):
    print("Acesso intermediário")
elif(usuario == "aluno" and senha == 123):
    print("Acesso báisco")
else:
    print("Acesso negado")
