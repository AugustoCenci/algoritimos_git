import random

print("Jogo: Adivinhe o numero!")

numeroSecreto = random.randint(1, 10)
jogador = int(input("Digite um numero de 1 a 10: "))
print("O numero secreto é:",numeroSecreto,)
if(jogador == numeroSecreto):
    print("Você acertou o numero secreto!")
else:
    print("Escolha errada!")