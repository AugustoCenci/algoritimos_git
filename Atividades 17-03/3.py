nota1 = float(input("Digite sua primeira nota: "))
nota2 = float(input("Digite sua segunda nota: "))
frequencia = int(input("Digite sua frequência (%): "))
media = (nota1 + nota2) /2
if(media < 3 or frequencia < 75):
    print("Média =",media,)
    print("Reprovado")
elif(media > 3 and media < 7):
    print("Média =",media,)
    print("Em exame")
else:
    print("Média =",media,)
    print("Aprovado")
