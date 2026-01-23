import time
import random
opcoes = ['pedra', 'papel', 'tesoura']
maquina = random.choice(opcoes)
print('========JOKENPO========')
print('''
[0] pedra
[1] papel
[2] tesoura''')
player = input('Sua escolha: ')

if player == '0':
    player = 'pedra'
elif player == '1':
    player = 'papel'
elif player == '2':
    player = 'tesoura'
else:
    print('Opcao invalida! Tente novamente')
    exit()
time.sleep(1)
print('JO')
time.sleep(1)
print('KEN')
time.sleep(1)

print('PO!!!')
print(f'Voce escolheu {player} e o jogador 2 escolheu {maquina}')

if player == maquina:
    print('Empate')
elif player == 'pedra' and maquina == 'tesoura':
    print('Voce venceu')
elif player == 'papel' and maquina == 'pedra':
    print('Voce venceu')
elif player == 'tesoura' and maquina == 'papel':
    print('Voce venceu')
else:
    print('Voce perdeu')

