renda = float(input("Digite sua renda: "))
nomeLimpo = str(input("Nome esta limpo? (s/n): "))
if (renda >= 3500 and nomeLimpo == "s"):
    print("Crédito aprovado")
elif(renda >= 2500 and renda <= 3500 and nomeLimpo == "s"):
    print("Crédito parcialmente aprovado")
else:
    print("Crédito negado")