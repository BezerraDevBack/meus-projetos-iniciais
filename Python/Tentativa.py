from random import randint
tentativas = 0
while True:
    num = int(input('Digite um numero entre 1 e 10: '))
    num_sorteado = randint(1, 10)
    tentativas += 1
    if num == num_sorteado:
        print(f'Parabéns, você acertou o número {num_sorteado} em {tentativas} tentativas!')
        break
    else:
        print(f'Você errou!. Tente novamente.')