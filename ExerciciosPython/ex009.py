'Faca um programa que leia um numero inteiro qualquer e exiba sua tabuada'
num = int(input('Qual tabuada deseja saber?'))
print(f'Tabuada do {num}:')
print('-' * 15)
for i in range (1, 11):
    print(f'{num} x {i:2} = {num * i}')
print('-' * 15)