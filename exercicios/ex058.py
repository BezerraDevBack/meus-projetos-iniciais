from random import randint
tentativa = 0
while True:
    jogador = int(input("Digite um número entre 0 e 10: "))
    computador = randint(0, 10)
    tentativa += 1
    if jogador != computador:
        print(f'Voce errou! Tente novamente.')
    if jogador == computador:
        print(f'Parabéns! Você acertou o número {computador} em {tentativa} tentativas.')
        break 