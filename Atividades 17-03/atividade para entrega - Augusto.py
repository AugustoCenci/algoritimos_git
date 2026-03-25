salario = float(input("Digite seu salário: "))
tempo = float(input("Digite seu tempo de trabalho(anos): "))
if(salario <= 500):
    reajuste = salario * 1.25
elif(salario <=1000 and salario > 500):
    reajuste = salario * 1.20
elif(salario <=1500 and  salario > 1000):
    reajuste = salario * 1.15
elif(salario <=2000 and salario > 1500):
    reajuste = salario * 1.10
else:
    reajuste = salario
if(tempo < 1):
    bonus = 0
elif(tempo >= 1 and tempo <=3):
    bonus = 100
elif(tempo >= 4 and tempo <= 6):
    bonus = 200
elif(tempo >= 7 and tempo <10):
    bonus = 300
elif(tempo > 10):
    bonus = 500
else:
    bonus = 0
print("Seu salário com possiveis reajustes e bonus sera de:" ,reajuste + bonus,)