from datetime import date
maior = 0
menor = 0
for i in range(1, 8):
    nascimento = int(input(f'Em que ano a {i}ª pessoa nasceu? '))
    idade = date.today().year - nascimento
    if idade >= 18:
        maior += 1
        print(f'A pessoa {i}ª e maior de idade')
    else:
        menor += 1
        print(f'A pessoa {i}ª e menor de idade')
print(f'{maior} pessoas sao maiores de idade e {menor} pessoas sao menores de idade')