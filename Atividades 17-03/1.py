idade = int(input("Digite sua idade: "))
autorizacao = str(input("Tem autorização? (s/n): "))
if (idade >= 18 or autorizacao == "s"):
    print("Entrada permitida")
else:
    print("Entrada negada")
            