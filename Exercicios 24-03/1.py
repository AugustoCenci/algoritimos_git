import random
print("Jogo Jokenpo!")

opcoes = ["Pedra", "Papel", "Tesoura"]
jogador = str(input("Escolha entre Pedra, Papel ou Tesoura: ").capitalize())
pc = random.choice(opcoes)
print("O computador escolheu:",pc,)
if (jogador == "Pedra" and pc == "Papel"):
    print("Seu adversário venceu!")
elif(jogador == "Tesoura" and pc == "Pedra"):
    print("Seu adversário venceu!")
elif(jogador == "Papel" and pc == "Tesoura"):
    print("Seu adversário venceu!")
elif(jogador == "Papel" and pc == "Pedra"):
    print("Você venceu!")
elif(jogador == "Pedra" and pc == "Tesoura"):
    print("Você venceu!")
elif(jogador == "Tesoura" and pc == "Papel"):
    print("Você venceu!")
elif(jogador == pc):
    print("Empate!")
else:
    print("Dados invalidos?")


