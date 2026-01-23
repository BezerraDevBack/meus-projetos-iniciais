fatorial = int(input('Digite um número para calcular seu fatorial: '))
expansao = ''
resultado = 1
c = fatorial
while fatorial < 0:
    fatorial = int(input('Número inválido. Digite um número não negativo para calcular seu fatorial: '))
while c > 0:
    resultado *= c
    expansao += f'{c} x ' if c > 1 else f'{c} = '
    c -= 1
print(f'O fatorial de {fatorial} é {expansao}{resultado}.')
