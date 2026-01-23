import datetime
idade = int(input('Qual ano voce nasceu? '))
ano = datetime.date.today().year
idade_Atual = ano - idade
if idade_Atual <= 9:
    print('Voce e um atleta MIRIM')
elif idade_Atual <= 14:
    print('Voce e um atleta INFANTIL')
elif idade_Atual <= 19:
    print('Voce e um atleta JUNIOR')
elif idade_Atual <= 25:
    print('Voce e um atleta SENIOR')
else:
    print('Voce e um atleta MASTER')
