frase = str(input('Digite sua frase: ')).lower().replace(' ', '')
palindromo = True
for i in range(len(frase) // 2):
    if frase[i] != frase[-i - 1]:
        palindromo = False
        break
if palindromo:
    print('E um palindromo')
else:
    print('Nao e um palindromo')
