valor = float(input("Valor da compra: "))
regiao = str(input("Região (sul/sudeste/norte/nordeste/centro-oeste) : "))
cupom = str(input("Cupom ? (s/n): "))
retirada =str(input("Retirada na loja? (s/n) : "))
if(valor >= 200 or cupom == "s" or retirada == "s"):
    print("Valor total do frete: Grátis")
elif(regiao == "sul" or regiao == "sudeste"):
    print("Valor total do frete: 10")
elif(regiao == "norte" or regiao == "nordeste" or regiao == "centro-oeste"):
    print("Valor total do frete: 20")
else:
    print("Dados inválidos")