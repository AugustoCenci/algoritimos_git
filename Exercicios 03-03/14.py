nome = str(input("Digite seu nome: "))
produto = str(input("Digite seu produto: "))
valor = float(input("Digite o valor do produto: "))
parcelas = int(input("Digite a quantidade de parcelas: "))
valorParcelas = valor / parcelas
print("O valor de cada parcela é de" ,valorParcelas, "sem juros")