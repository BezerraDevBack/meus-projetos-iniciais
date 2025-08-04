NP1 = float(input('Qual a sua nota da NP1? '))
NP2 = float(input('Qual a sua nota da NP2? '))
PIM = float(input('Qual a sua nota do PIM? '))
MS = ((NP1 * 4) + (PIM * 2) + (NP2 * 4)) / 10
print('Sua media final e: {}'.format(MS))
if MS >= 7:
    print('Voce esta APROVADO!')
else:
    print('Voce nao esta aprovado, tera que fazer o EXAME!')
