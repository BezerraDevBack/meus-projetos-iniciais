n1 = float(input('Digite a primeira nota: '))
n2 = float(input('Digite a segunda nota: '))
media = (n1 + n2) / 2
if media == 10:
    print(f'Sua media final e: {media}')
    print('Parabens, voce esta aprovado com nota maxima')
elif media >= 7:
    print(f'Sua media final e: {media}')
    print('Parabens, voce esta aprovado')
else:
    print(f'Sua media final e: {media}')
    print('Que pena, voce esta reprovado!')
    print('Estude mais!')
